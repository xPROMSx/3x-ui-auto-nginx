---
title: "Update center"
description: "Update VPM, apps, the Xray core, or Nginx settings separately and verify the result."
---

# Update center {.vpm-guide}

[VPM guide](index.md) · [Premium overview](../index.md)

Connect to your VPS over SSH as root, run `vpm`, and open **[5] Update center**. For routine maintenance, check the Manager first, then return to the center and update apps one at a time as needed. Before changing apps, [save a backup](backup.md#create) and pick a time when a brief interruption is acceptable.

An arrow marks an app with a confirmed update. The banner at the top shows a Manager update. **Available** counts the Manager, one update per app, and any applicable Nginx configuration update. App numbers change. Select items by name. **Check for updates** refreshes the information. An upstream release can be available before VPM offers it in a verified bundle.

## Manager {#manager}

1. In the center, select **[1] VPS Premium Manager**, compare versions, and confirm the update.
2. Wait for the menu and check the version in the header. If the session ended, run `vpm` again. The apps keep running with their current versions. A Manager update requires no VPS reboot.
3. For app maintenance, reopen **[5] Update center** and select the component you need.

If an older VPM 2.x version cannot verify access, open [VPM Assistant](https://t.me/VPManagerApp) and select **🚀 Install or update → 📋 Copy command**. Run the fresh command in the VPS terminal as root. If VPM requests a code, [get a new one](setup.md#activate) and confirm the offered update. You do not need to reinstall Ubuntu or the apps.

## 3X-UI and its built-in Xray core {#panel}

1. In the center, select **3X-UI**. You can also use **[1] 3X-UI** → **Update 3X-UI**. One action compares panel and core versions independently and offers upgrades for outdated components. A component newer than VPM's offer may remain in place while the other is updated.
2. Read the summary. VPM may offer technical connection settings or a Clash template change even when versions match. An update can recreate a deleted standard connection in a disabled state, without its old clients or links. Avoid editing the dashboard during the operation. Confirm the changes you need and wait for the result.
3. Check the versions, sign in to the dashboard, refresh a subscription in your client app, and test a connection. If the panel was already stopped, start it from the 3X-UI menu when needed.

VPM recommends this route. Supported native updates through the dashboard and `x-ui` SSH menu also work. If your panel is newer than VPM's offer, wait for a compatible release before using VPM to reconcile its technical settings.

## XRAY and geodata {#xray}

Select **XRAY** in the center or **Update XRAY and geodata** in the app menu. Geodata contains lists of addresses and domains used in routing. If XRAY is stopped, start it from its app menu first. Check both versions and confirm. Connections may briefly drop. Afterward, check the versions and an existing client connection.

## Telegram Proxy {#telegram}

Select **Telegram Proxy** in the center or **Update Telegram Proxy** in the app menu. Review the Telemt version, confirm, and wait for completion. Check the proxy status in Telegram and send a message using the existing connection.

## AdGuard Home {#adguard}

Open the center or **[4] AdGuard Home** → **Update AdGuard Home**. VPM checks the latest stable release on request. After a check from the center, its result is visible in the main menu until the current session ends. Select **Check for updates** to refresh it. **Source unavailable** means VPM could not retrieve a result.

If AdGuard Home is stopped, start it in its app menu. Review the versions and summary, then confirm. If the summary includes AGH route changes, the update also applies the managed Nginx configuration. Web dashboard updates are disabled. Afterward, sign in to the dashboard and [test DNS from a device](adguard.md#doh).

## Nginx configuration {#nginx}

Nginx accepts HTTPS requests and routes them to installed apps. **Nginx configuration** applies the current managed settings, including routes for neighboring apps. This preserves the Nginx package version, apps, and certificates. If you skipped several releases, apply the latest configuration in one step.

1. Look for **Nginx configuration** under **[5] Update center**. The item only appears when VPM confirms applicable changes. It is absent when there are no differences or another operation has already applied them. If VPM specifically says it could not verify the configuration, see [troubleshooting](troubleshooting.md#updates).
2. Select the item and confirm **Update**. VPM checks the configuration before gracefully reloading it. Checking for updates or updating Manager alone leaves these changes pending.
3. Check for success and verify your existing dashboards and connections. Once there are no remaining changes, the item disappears. Applying configuration requires no VPS reboot.

## Ubuntu and the Nginx package {#system}

Maintain the Nginx Stable package and Ubuntu packages under [VPS settings](settings.md#automatic). If Ubuntu requests a reboot after a system update, schedule a suitable time. Run `vpm` again when the session has ended or when local recovery tells you to return.

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/updates/](https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/updates/)

    [Terms of use for project materials](../../terms.md)
