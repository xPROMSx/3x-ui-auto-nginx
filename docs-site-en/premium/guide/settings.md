---
title: "VPS settings"
description: "VPS Premium Manager 2.4."
---

# VPS settings {.vpm-guide}

[VPM guide](index.md) · [Premium overview](../index.md)

Connect to your VPS over SSH as root, run `vpm`, and select **[8] VPS settings**. Viewing status and returning with **[0]** leave server settings unchanged.

## Ubuntu, Nginx Stable, and reboot time {#automatic}

**Automatic updates.** In **[8] → [2] Automatic updates**, choose **Enable** or **Change time**. Enter a time in HH:MM outside the 02:00 to 02:59 maintenance window, using the VPS's local clock. Enter selects 03:30. VPM may offer this mode when you install your first app. Choose [0] on that prompt to keep the OS settings as they are.

| VPS local time | Action |
| --- | --- |
| 02:00 | Check package indexes and download eligible updates. |
| 02:10 | Install Ubuntu security updates and nginx.org Stable packages once the shared base is ready. |
| Chosen time | Reboot if Ubuntu requires it. |

**A reboot interrupts active connections, including SSH.** Check the saved time in the menu. The schedule follows the VPS's time zone. A busy APT can delay updates. Changing the time or choosing **Disable** leaves any reboot already scheduled by Ubuntu in place. Use `shutdown --show` to check it. If VPM marks the policy as unverified, check with support before editing OS files.

**Manual update.** Choose **[8] → [1] System update** during a maintenance window. Confirm to update available packages from configured sources. Services can restart. The existing schedule stays in place, and a manual update does not schedule a reboot. If Ubuntu recommends rebooting after success, run `sudo reboot` at a convenient time. If APT is busy, wait for it to finish. If package configuration fails, run `dpkg --audit` as root and check the error. Some packages may already have updated.

The Nginx Stable package is maintained alongside OS packages. [Nginx configuration](updates.md#nginx) applies app routing changes separately. VPM prepares its Stable base when installing apps and retains it after the last app is removed.

## Firewall and SSH {#firewall}

Go to **[8] → [3] UFW firewall** to see rules or enable protection. When installing an app, VPM enables UFW and checks the managed rules and SSH access. If the SSH check fails, keep the current session open and use the provider console to check access. Make sure you can open a second SSH session. VPM accounts for the current port and access restrictions. Installing Manager alone leaves UFW unchanged. Disabling UFW can expose services to the internet, so inspect the rules when troubleshooting.

## Swap {#swap}

Swap uses disk space when memory is under pressure. In **[8] → [4] Swap file**, view memory and swap usage, choose 1 or 2 GiB if needed, and confirm. VPM manages its own swap file and preserves other swap. Replacement needs space for the new file plus a reserve for the system. Removing swap requires available RAM. If VPM stops the operation, review the reason it gives. After a change, verify the new size in the same menu.

## Network settings and IPv6 {#network}

When installing network apps, VPM checks Nginx limits. With the default CUBIC policy and kernel support, VPM may enable BBR for new TCP connections. Explicit administrator settings are preserved. Installing AdGuard Home alone leaves the TCP algorithm unchanged. The VPS menu has no switches for these optimizations.

A public IPv4 address is enough to get started. For AAAA records with 3X-UI or standalone XRAY, use a working public IPv6 address on the same VPS and an IPv6-capable shared base. Keep a single A record without AAAA for Telegram Proxy and AdGuard Home. For a cascade, select IPv6 only if the entry VPS can reach the exit at that address.

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/settings/](https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/settings/)

    [Terms of use for project materials](../../terms.md)
