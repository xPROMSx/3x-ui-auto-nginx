---
title: "3X-UI"
description: "VPS Premium Manager 2.4."
---

# 3X-UI {.vpm-guide}

[VPM guide](index.md) · [Premium overview](../index.md)

Install the web dashboard with its built-in Xray core, create your first client, and connect a device. If 3X-UI is already installed, see [client management](#clients), [changing domains](#domains), or [updates](updates.md#panel).

## Install and make your first connection {#install}

Use an [activated VPM](setup.md#activate) with no standalone XRAY installation. [Prepare two different names](setup.md#choose-apps) with A records pointing to your VPS's IPv4 address. The defaults are enough for your first connection. If you need additional connection types, select them now. VPM cannot add skipped types after installation.

1. **VPS terminal, root.** Run `vpm`, open **[1] 3X-UI**, and select **[1] Install 3X-UI**.
2. Enter the dashboard and subscription name, such as `panel.example.com`, then the REALITY name, such as `edge.example.com`. Enter names without `https://` or a path.
3. At **Add more connections?**, press Enter for the default VLESS REALITY Vision and VLESS XHTTP. Select **Yes, choose connections** to pick extras. See the [options and requirements](#extra).
4. On the **Routing** screen, select **Keep default settings** for a first connection. This choice concerns Russian IP addresses and domains. You can block them or route them through Cloudflare WARP. Choosing WARP registers it and accepts Cloudflare's terms.
5. Answer yes to **Create the first client and subscription?**. Check the IPv4 address against the one your provider lists. Review the names, connections, and client on the **Setup summary** screen. Confirm installation. If VPM offers [automatic Ubuntu updates](settings.md#automatic), make your choice before continuing.
6. On **Save credentials**, store the full dashboard URL, login, password, and subscription link somewhere secure. VPM displays the password during installation. Press Enter to page through the details. Select **[1]** for the subscription QR code. If it will not fit in your terminal, copy the link.
7. **Browser.** Open the full dashboard URL and sign in with the saved credentials. **On your device**, install [Happ](https://happ.info/) or a [compatible client](../../guides/clients.md). In Happ, copy the subscription URL on your device, tap **+**, and import it from the clipboard. Refresh the subscription, select VLESS REALITY Vision, and connect. [Happ instructions for adding a subscription](https://www.happ.su/main/faq/adding-configuration-subscription).

**Check the result.** Open a site that loaded before you connected. Check that the client shows an active connection and traffic. If the dashboard or connection is unavailable, [check the URL and service status](troubleshooting.md#panel).

## Extra connections {#extra}

| Setup option | What to do after installation |
| --- | --- |
| Hysteria2 | Check that your provider allows the UDP port and use a compatible client. |
| VLESS WebSocket + Trojan gRPC | Check that your app supports the connection type you select. |
| AmneziaWG 3.1 | Create a separate AmneziaWG client in the dashboard, restart Xray from the dashboard to apply the change, and import the client's settings into a compatible app. |
| VLESS XHTTP CDN | Configure the Host for your CDN and enable the prepared connection in the dashboard. It stays disabled until you do so. |

You can keep unused connection types disabled in the dashboard. Restarting Xray may interrupt active connections.

## Server details and client management {#clients}

In the VPS terminal, open `vpm` → **[1] 3X-UI** → **Server details and diagnostics**. This shows the dashboard URL, login, REALITY domain, and subscription details. For an individual subscription link, open **Clients** in the dashboard, select that client, and choose **Sub links** from the actions menu. Copy the subscription URL from the result. If you forgot your password, run `x-ui` over SSH and choose **7. Reset Username & Password**. Save the new credentials.

Use the dashboard to rename, enable, or disable connections, add or disable clients, and edit quotas and routing rules. To add someone, open **Clients** → **Add Clients**. In the client form, enter a unique name in **Email**, keep the client enabled, and select the connections it needs under **Attached inbounds**. Save, retrieve the new subscription URL, and check it in the client app. Disabling a client removes its access. Save routing changes outside VPM operations, especially during [cascade setup](cascade.md).

`x-ui` opens the panel's native SSH menu for maintenance and supported updates. For the panel and built-in core, start with [VPM's update process](updates.md#panel). Nginx relies on managed ports and paths for the dashboard and subscriptions. Editing them by hand can break URLs and affect maintenance. Use the procedure below to change domain names.

## Change domains {#domains}

1. **DNS dashboard.** Prepare A records for the new names. Keep the old records until verification is complete. Tell your users their links will change and [save a backup](backup.md#create).
2. **VPS terminal, root.** In `vpm` → **[1] 3X-UI**, select **Change domains**. Choose **Panel and subscription domain**, **REALITY domain**, or **Both domains**. Enter your unused names as prompted and review the summary. Avoid saving dashboard changes during the switch. Connections may briefly drop.
3. **Browser and client apps.** Open the new full dashboard URL from the server details. Give clients their current subscription links and updated settings for manual connections, including AmneziaWG. Verify at least one connection with the new address before removing old DNS records.

If the operation was interrupted, [return through VPM](troubleshooting.md#recovery).

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/3x-ui/](https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/3x-ui/)

    [Terms of use for project materials](../../terms.md)
