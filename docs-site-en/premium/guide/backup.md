---
title: "Backup, restore, and migration"
description: "User guide for VPS Premium Manager 2.4."
---

# Backup, restore, and migration {.vpm-guide}

[VPM guide](index.md) · [Premium overview](../index.md)

- [Create and download a backup](#create)
- [Restore apps on the same VPS](#restore)
- [Move apps to a new VPS with a different IP](#migrate)

A single VPM 2.x archive contains the installed apps, settings, clients, data, and certificates. It covers the apps rather than the full operating system. **The archive is unencrypted and contains secrets.** Keep it off the VPS in secure storage only you can access. Use your own VPM 2.x archives. VPM 1.x backups and backups from standalone free projects are incompatible.

## Create and download a backup {#create}

1. **Source VPS, SSH as root.** Run `vpm` → **[6] Backup** → **[1] Create backup**. Read the warning and confirm. Avoid changing dashboard settings while VPM copies data. Telegram Proxy and AdGuard Home connections may briefly drop.
2. After **Backup created**, write down the exact filename in `/var/backups/vpm/`. Use the same SSH account for the download that you used before `sudo -i`. Exit VPM, stay in the root shell, and run the following. Set `archive` to your filename and `transfer_user` to your SSH username.

    ```bash
    archive=vpm-20261216-153000.tar.gz
    transfer_user=root
    transfer_dir=$(mktemp -d)
    install -o "$transfer_user" -m 0600 "/var/backups/vpm/$archive" "$transfer_dir/$archive" &&
      chown "$transfer_user" "$transfer_dir" &&
      ls -ld "$transfer_dir" "$transfer_dir/$archive"
    ```

    Copy the full temporary path from the output. The original stays on the source VPS, and the temporary directory holds a separate private copy for download.
3. **Your computer.** Open a terminal in your private backup folder. Run `scp`, replacing `root` with your SSH username, `192.0.2.10` with the source VPS IP, and the temporary path with the one you just copied. For an SSH port other than 22, add `-P PORT_NUMBER` before the address.

    ```bash
    scp -p root@192.0.2.10:/tmp/tmp.EXAMPLE/vpm-20261216-153000.tar.gz .
    ```

4. Compare the local filename and size with the file on the VPS. **On the source VPS**, remove the temporary copy after the download succeeds.

    ```bash
    rm -- "$transfer_dir/$archive" && rmdir -- "$transfer_dir"
    ```

    The archive remains visible under **[6] → [2] List backups**. The list reads summary information. Restore checks the complete archive.

## Restore apps on the same VPS {#restore}

You need your own VPM 2.x archive and an activated VPM on the same Ubuntu version and amd64 architecture used for the backup. The original domain names must still point to this VPS. If your archive is only on your computer, [upload it with SCP](#upload) using this VPS's address.

1. **This VPS, SSH as root.** Run `vpm` → **[6] Backup** → **[3] Restore from backup**. Select the archive by filename and UTC time.
2. Review the app and removal lists. **Confirmation replaces apps and their data with the backup. Apps absent from the backup are removed.** Save any current data you need before confirming. The target's registration, Manager version, and SSH access remain in place. Confirm and avoid dashboard changes until restoration finishes.
3. After the success message, check the app list and statuses, sign in to dashboards, and try existing client connections. Services stopped at backup time remain stopped. If SSH drops, [return through VPM](troubleshooting.md#recovery).

## Move apps to a new VPS {#migrate}

You need a source backup, a clean new VPS with the **same Ubuntu release** on **amd64**, access to the original names' DNS dashboard, and an active subscription. First [install and activate VPM](setup.md#activate) on the new VPS. Leave its app list empty. Keep the source VPS available until you've verified the move.

1. **Source VPS and your computer.** [Create and download a fresh backup](#create). Where possible, avoid data changes between the backup and switchover.
2. **New VPS and your computer.** [Upload the archive with SCP](#upload). Verify the name, size, and permissions in the new VPS's backup folder.
3. **DNS dashboard.** Point the A records for all original names to the new IPv4 address. Remove obsolete AAAA records or replace them with confirmed IPv6 addresses where the app supports IPv6. VPM leaves DNS records to you. Wait until [the DNS check](troubleshooting.md#dns) shows the new address. Switching DNS may interrupt service briefly. If the saved certificate has expired, the new VPS needs reachable TCP/80 for issuance.
4. **New VPS, SSH as root.** Open `vpm` → **[6] Backup** → **[3] Restore from backup** and pick the uploaded archive. If it contains Telegram Proxy and VPM asks for IPv4, use the new VPS's public address from your provider's dashboard.
5. Review the app list. **Confirmation replaces the target's apps and data. Apps absent from the archive are removed.** Save any target data you need before confirming. Registration, SSH, and the Manager version stay with the new VPS. Confirm and wait for the result.
6. **Browser and client devices.** Sign in to the dashboards using the old names, refresh subscriptions, and test existing connections, Telegram, and DNS as applicable. If a profile used the old IP directly, update its address. Check services and VPS settings in VPM and create a new backup. Retire the old VPS only after these checks.

### Upload your archive with SCP {#upload}

1. **Target VPS.** As root, open `vpm` → **[6] → [3] Restore from backup**. This prepares the backup directory. Exit VPM. Back in the original shell for your SSH login (before `sudo -i`, if you needed it), create a private temporary directory.

    ```bash
    mktemp -d
    ```

2. **Your computer.** Run the command from your private backup folder. Substitute your filename, SSH username, target VPS IP, and the path you just created on that VPS. For a nonstandard SSH port, add `-P PORT_NUMBER`.

    ```bash
    scp -p vpm-20261216-153000.tar.gz root@192.0.2.20:/tmp/tmp.EXAMPLE/
    ```

3. **Target VPS, root.** Enter the actual path and filename below. If an archive with that name is already in `/var/backups/vpm/`, first confirm which one you need. These commands skip replacement.

    ```bash
    archive=vpm-20261216-153000.tar.gz
    transfer_dir=/tmp/tmp.EXAMPLE
    test ! -e "/var/backups/vpm/$archive" &&
      install -o root -g root -m 0600 "$transfer_dir/$archive" /var/backups/vpm/ &&
      ls -l "/var/backups/vpm/$archive"
    ```

    Check the name and size, then remove the temporary copy and empty directory with `rm -- "$transfer_dir/$archive" && rmdir -- "$transfer_dir"`.

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/backup/](https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/backup/)

    [Terms of use for project materials](../../terms.md)
