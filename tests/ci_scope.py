"""Select hosted CI from the event and Git history, and validate documentation."""
import html
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

READMES = {'README.md', 'README_EN.md', 'README_RU.md', 'README_AR.md',
           'README_FA.md', 'README_ES.md', 'README_TR.md', 'README_ZH_CN.md'}
INSTRUCTIONS = {'AGENTS.md', 'CLAUDE.md', 'CONTRIBUTING.md'}
SITE_TEMPLATE = 'docs-site-overrides/main.html'


def git(*args):
    return subprocess.check_output(['git', *args], stderr=subprocess.PIPE, timeout=30)


def changed_paths(data):
    fields = data.split(b'\0')
    if fields[-1] != b'' or (len(fields)-1) % 2:
        raise ValueError('Ambiguous diff records')
    result = []
    for status, raw in zip(fields[:-1:2], fields[1:-1:2]):
        path = raw.decode('utf-8')
        if status not in (b'A', b'M', b'D') or not path or path in {p for _, p in result}:
            raise ValueError('Unsupported diff status')
        if str(PurePosixPath(path)) != path or '..' in PurePosixPath(path).parts or path.startswith('/'):
            raise ValueError('Noncanonical path')
        if '\\' in path or any(ord(c) < 32 or ord(c) == 127 for c in path):
            raise ValueError('Noncanonical path')
        result.append((status.decode(), path))
    if not result:
        raise ValueError('Empty diff')
    return result


def allowed(path):
    p = PurePosixPath(path)
    return (path in READMES or path in INSTRUCTIONS or path == 'zensical.toml'
            or (p.parts[0] == 'docs' and p.suffix == '.md')
            or (p.parts[0] == 'docs-site' and p.suffix in ('.md', '.png', '.css'))
            or (p.parts[0] == 'docs-site-en' and p.suffix == '.md')
            or path in ('docs-site-en/nav.toml', SITE_TEMPLATE,
                        'docs-site/google8b3bf29f3d844127.html')
            or (p.parts[:2] == ('assets', 'support') and p.suffix == '.png'))


def blob(ref, path):
    return git('show', ref+':'+path)


def presentation(path):
    return (path in {'assets/cover-sites/tools/generate.py', 'assets/cover-sites/data/variants.json',
                     'assets/diagnostics/index.html', 'assets/diagnostics/librespeed/speedtest.js',
                     'assets/diagnostics/librespeed/speedtest_worker.js'}
            or (path.startswith('assets/cover-sites/templates/')
                and PurePosixPath(path).suffix in ('.html', '.css', '.js', '.ico', '.svg', '.txt')))


def classify(event, payload, sha):
    if event not in ('pull_request', 'push'):
        return 'full', 'Manual or unknown event', None
    try:
        base, head = ((payload['pull_request']['base']['sha'], payload['pull_request']['head']['sha'])
                      if event == 'pull_request' else (payload['before'], sha))
        for ref in (base, head):
            if not re.fullmatch('[0-9a-f]{40}', ref) or ref == '0'*40:
                raise ValueError('Invalid revision')
            git('cat-file', '-e', ref+'^{commit}')
        if git('rev-parse', '--is-shallow-repository').strip() != b'false':
            raise ValueError('Incomplete history')
        if git('rev-parse', 'HEAD').decode().strip() != head:
            raise ValueError('Checkout does not match event head')
        if event == 'pull_request':
            base = git('merge-base', base, head).decode().strip()
        else:
            git('merge-base', '--is-ancestor', base, head)
        changes = changed_paths(git('diff', '--name-status', '-z', '-M', '-C', '--find-copies-harder', base, head, '--'))
        for status, path in changes:
            for ref in ([base] if status == 'D' else [head] if status == 'A' else [base, head]):
                entry = git('ls-tree', ref, '--', path).split(b'\t')[0].split()
                if len(entry) != 3 or entry[1] != b'blob' or entry[0] not in (b'100644', b'100755'):
                    raise ValueError('Unknown or nonregular file type')
                if entry[0] != b'100644' and (event == 'pull_request' or allowed(path)):
                    raise ValueError('Executable outside the lightweight scope')

        docs = (base, head, changes) if all(allowed(path) for _, path in changes) else None
        if event == 'pull_request':
            repo = payload.get('repository') or {}
            source = payload['pull_request']['head'].get('repo') or {}
            if not repo.get('id') or source.get('id') != repo['id']:
                return 'full', 'External or unidentified PR source', docs
        if docs:
            return 'docs-only', 'Allowlisted regular documentation files', docs
        if event == 'pull_request':
            if all(status == 'M' and presentation(path) for status, path in changes):
                return 'fast', 'Internal presentation changes only', None
        elif all(allowed(path) or path == 'x-ui-latest.sh'
                 or path.startswith(('tests/', '.github/workflows/'))
                 or (status != 'A' and path.startswith(('assets/', 'tools/')))
                 for status, path in changes):
            return 'fast', 'Protected main push with a known diff', None
        return 'full', 'Change outside the lightweight scope', None
    except (KeyError, TypeError, ValueError, UnicodeError, subprocess.SubprocessError, OSError):
        return 'full', 'Uncertain Git history or file type', None


def validate_png(data):
    if len(data) > 16*1024*1024 or not data.startswith(b'\x89PNG\r\n\x1a\n'):
        raise ValueError('Invalid PNG signature/size')


def references(text):
    # Ignore examples in code; inspect file destinations, not Markdown rendering.
    text = re.sub(r'(?ms)^\s*(`{3,}|~{3,}).*?^\s*\1\s*$', '', text)
    text = re.sub(r'`[^`\n]*`', '', text)
    targets = re.findall(r'!?\[[^\]\n]*\]\(\s*(<[^>\n]+>|[^\s)]+)', text)
    targets += re.findall(r'(?m)^\s*\[[^\]\n]+\]:\s*(<[^>\n]+>|\S+)', text)
    targets += re.findall(r'(?i)\b(?:src|href)\s*=\s*[\"\']([^\"\']+)[\"\']', text)
    return set(html.unescape(t.strip('<>')) for t in targets)


def local_path(root, document, target):
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or not parsed.path: return None
    path = unquote(parsed.path)
    candidate = root/path.lstrip('/') if path.startswith('/') else root/Path(document).parent/path
    resolved = candidate.resolve()
    if not resolved.is_relative_to(root): raise ValueError('Local reference leaves working tree')
    # The English build copies the Russian assets and stylesheets into its tree.
    if document.startswith('docs-site-en/') and not resolved.exists():
        relative = resolved.relative_to(root)
        if relative.parts[:2] in (('docs-site-en', 'assets'), ('docs-site-en', 'stylesheets')):
            resolved = (root / 'docs-site' / relative.relative_to('docs-site-en')).resolve()
            if not resolved.is_relative_to(root): raise ValueError('Local reference leaves working tree')
    return resolved


def smoke(base, head, changes):
    root = Path(git('rev-parse', '--show-toplevel').decode().strip()).resolve()
    changed = {(root/path).resolve() for _, path in changes}
    for status, path in changes:
        print('Verified path: '+json.dumps(path, ensure_ascii=True)+' ('+status+')')
        if status == 'D': continue
        data = blob(head, path)
        if path.endswith('.png'):
            validate_png(data)
        else:
            text = data.decode('utf-8')
            # Jinja URLs are resolved in the separate strict bilingual site build.
            if path == SITE_TEMPLATE: continue
            previous = references(blob(base, path).decode('utf-8', errors='replace')) if status == 'M' else set()
            for target in references(text):
                destination = local_path(root, path, target)
                if destination is None: continue
                if destination.exists(): continue
                # Do not block unrelated edits on pre-existing broken references.
                if target in previous and destination not in changed: continue
                raise ValueError('Missing local reference in '+path)
    git('diff', '--check', base, head, '--')


def main():
    try:
        payload = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text())
    except (OSError, KeyError, ValueError): payload = {}
    mode, reason, docs = classify(os.environ.get('GITHUB_EVENT_NAME'), payload, os.environ.get('GITHUB_SHA'))
    print('CI MODE: '+mode)
    print(reason)
    if docs:
        try: smoke(*docs)
        except (ValueError, OSError, subprocess.SubprocessError):
            print('DOCS SMOKE: FAIL — invalid text, image, local reference or diff whitespace', file=sys.stderr)
            return 1
        print('DOCS SMOKE: PASS')
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a') as out: out.write('mode='+mode+'\n')
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as out:
            out.write('## CI scope\n\nMode: **'+mode+'**\n\n'+reason+'\n')
            if docs:
                out.write('\nDocumentation smoke: PASS.\n')
                for status, path in docs[2]: out.write('\n- '+status+' <code>'+html.escape(path)+'</code>')
    return 0


if __name__ == '__main__':
    sys.exit(main())
