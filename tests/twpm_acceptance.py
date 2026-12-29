"""Private root fixtures for RealIntegration, using verified TWPM v2.0.0 sources."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from test_domains import DomainFixture
from test_manager import tty_run
from test_personal_backup import INSTALLER, relocated
from test_personal_xhttp import render

SOURCES = {
    'install.sh': '463a70a47ae99d1b5511cffc8f049015753e36a7b59532515dec0fd75cc7c475',
    'lib/safety.py': '9e1c018ae8e6c0598887e21346786ffebc0b76abb242f22998e583ac905ece1a',
}
check = unittest.TestCase()


def bootstrap(root, first):
    # Replace GitHub responses only. Run the original version, pair, transaction
    # and launcher code under the real option 4, entirely in a temporary tree.
    for directory in ('opt','usr/local/bin','etc/nginx/stream-enabled','etc/x-ui','run/lock','var/lib/telemt'):
        (root/directory).mkdir(parents=True,exist_ok=True)
    for file in ('etc/nginx/nginx.conf','etc/nginx/stream-enabled/stream.conf','etc/x-ui/x-ui.db'):
        (root/file).touch()
    (root/'etc/os-release').write_text('ID=ubuntu\nVERSION_ID=26.04\n')
    data=root/'var/lib/telemt/state'
    data.write_text('unchanged')
    library=root/'auto'
    library.write_text(relocated(INSTALLER,root))
    entry=root/'entry'
    entry.write_text(f'source "{library}"\n'+r'''
recover_domain_operation() { :; }
systemctl() { [[ $1 == is-active ]]; }
nginx() { [[ $* == '-t -q' ]]; }
curl() { cp "$FIXTURE/download" "${@: -1}"; }
entrypoint
''')
    (root/'download').write_text(r'''
source "$FIXTURE/install.sh"
resolve_manager_repository() { :; }
resolve_manager_release() { MANAGER_TAG=${VERSION:-v$LATEST}; }
download_manager_pair() {
    local tag=${MANAGER_TAG#v}
    cat > "$BOOTSTRAP_TMP/telemt-web-manager.sh" <<EOF
#!/usr/bin/env bash
# Telegram Web Proxy Manager.
set +x
set -Eeuo pipefail
umask 077
export LC_ALL=C
readonly SCRIPT_VERSION=$tag
[[ -t 0 && -t 1 ]]
echo OPENED-\$SCRIPT_VERSION
EOF
    printf '%s\n' '#!/usr/bin/env python3' '"""Strict, read-only parsers and staged Nginx plans."""' \
        "UPDATE_MANAGER_VERSION = '$tag'" > "$BOOTSTRAP_TMP/safety.py"
}
bootstrap_main "$@"
''')
    manager=root/'opt/telemt-web-manager/telemt-web-manager.sh'
    helper=manager.parent/'lib/safety.py'

    def launch(latest, expected=None, refusal=None):
        before=(manager.read_bytes(),helper.read_bytes()) if refusal else None
        code,text=tty_run(entry,b'1\n4\n\n',env={'FIXTURE':str(root),'LATEST':latest})
        check.assertEqual(code,1 if refusal else 0,text)
        if refusal:
            check.assertIn(refusal,text)
            check.assertNotIn('OPENED-',text)
            check.assertTrue(before==(manager.read_bytes(),helper.read_bytes()))
        else:
            check.assertIn('OPENED-'+(expected or latest),text)
        check.assertEqual(data.read_text(),'unchanged')

    launch(first)
    if first.startswith('1.'):
        launch('2.0.0',expected=first)
    else:
        launch('2.1.0')
        launch('2.0.0',refusal='automatic downgrade refused')
        launch('3.0.0',refusal='cross-major update refused')
        with manager.open('a') as out:
            out.write('readonly SCRIPT_VERSION=1.3.5\n')
        launch('2.1.1',refusal='ambiguous installed SCRIPT_VERSION')


def routes(root, ipv6):
    f=DomainFixture(root/'auto-stack')
    host='telegram.example'
    f.cert(host)
    live=f.p('/etc/nginx')
    main=live/'nginx.conf'
    main.write_text(main.read_text().replace('http {','http { include /etc/nginx/conf.d/*.conf;'))
    if not ipv6:
        for path in (f.module.STREAM,f.module.HTTP):
            f.write(path,render('cat > '+path,ipv6_listen=''))
    before=f.state()
    stream=f.p(f.module.STREAM).read_text()
    tree=root/'plan'
    shutil.copytree(live,tree,symlinks=True)
    for path in tree.rglob('*'):
        if path.is_symlink():
            target=tree/path.readlink().relative_to('/etc/nginx')
            path.unlink()
            path.symlink_to(target)
        elif path.is_file():
            path.write_text(path.read_text().replace('/etc/nginx/',str(tree)+'/'))
    output=root/'plan.json'
    args=[tree,host,output,'/var/lib/telemt-web-manager-acme']
    flag=str(int(ipv6))
    site=['a'*64,'18081',root/'manifest.json',flag]
    owned={}
    for command,params,count in [('acme-plan',[flag],1),('nginx-site-plan',site,3),
                                 ('acme-plan',[flag],0),('nginx-site-plan',site,0)]:
        subprocess.run([sys.executable,root/'safety.py',command,*args,*params],check=True)
        plan=json.loads(output.read_text())
        if command=='nginx-site-plan':
            check.assertEqual(plan['mode'],'stream')
        check.assertEqual(len(plan['edits']),count)
        for edit in plan['edits']:
            path=Path(edit['path'])
            dest=live/path.relative_to(tree)
            check.assertIsNone(edit['old'])
            check.assertFalse(dest.exists())
            path.parent.mkdir(exist_ok=True)
            path.write_text(edit['content'])
            dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(path,dest)
            owned[dest]=dest.read_bytes()
    check.assertIn(live/'sites-enabled/zz-telemt-web-manager-acme.conf',owned.keys())
    check.assertIn(b'listen 127.0.0.1:7444 ssl',owned[live/'conf.d/telemt-web-manager.conf'])
    check.assertIn(b'127.0.0.1:7444',owned[live/'stream-upstreams.d/telemt-web-manager.conf'])
    check.assertIn(b'telegram.example twm_frontend;',owned[live/'stream-sni.d/telemt-web-manager.conf'])
    for path in tree.rglob('*'):
        if path.is_file() and not path.is_symlink():
            text=path.read_text().replace('/etc/letsencrypt/',str(f.p('/etc/letsencrypt'))+'/')
            path.write_text(text.replace('/run/nginx.pid',str(root/'nginx.pid')))
    subprocess.run([os.environ['NGINX_BIN'],'-t','-q','-p',str(tree)+'/', '-c',tree/'nginx.conf'],check=True)
    check.assertTrue(before==f.state())
    f.fault='verifying new stack'
    with check.assertRaises(subprocess.CalledProcessError):
        f.change('new-panel.example','new-cover.example')
    check.assertTrue(before==f.state())
    check.assertEqual(f.p(f.module.STREAM).read_text(),stream)
    check.assertTrue(all(p.read_bytes()==data for p,data in owned.items()))
    f.fault=None
    f.change('new-panel.example','new-cover.example')
    check.assertEqual(f.operation.discover()['telemt']['domains'],[host])
    check.assertEqual(f.p(f.module.STREAM).read_text(),stream.replace(f.panel,'new-panel.example').replace(f.reality,'new-cover.example'))
    for table in ('clients','client_inbounds','users','client_traffics'):
        check.assertTrue(f.state()[table]==before[table],'User state changed')
    check.assertTrue(all(p.read_bytes()==data for p,data in owned.items()))


if __name__=='__main__':
    for version,ipv6 in [('1.3.5',False),('2.0.0',True)]:
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            for path,digest in SOURCES.items():
                name=Path(path).name
                source=(Path(sys.argv[1])/name).read_bytes()
                check.assertEqual(hashlib.sha256(source).hexdigest(),digest)
                if name=='install.sh':
                    source=relocated(source.decode(),root).replace('/run/lock/',str(root)+'/run/lock/').encode()
                (root/name).write_bytes(source)
            bootstrap(root,version)
            routes(root,ipv6)
