---
title: "Standalone XRAY"
description: "VPS Premium Manager 2.4."
---

# Standalone XRAY {.vpm-guide}

[VPM guide](index.md) · [Premium overview](../index.md)

XRAY handles connections without a web dashboard. VPM manages clients, subscriptions, and updates in the terminal. For the Xray core bundled with 3X-UI, use [3X-UI](3x-ui.md).

## Install and make your first connection {#install}

Use an [activated VPM](setup.md#activate) with no 3X-UI installation. [Prepare your names](setup.md#choose-apps) on the public IPv4 address. Certificates require TCP/80 to be reachable. Clients connect on TCP/443.

1. **VPS terminal, root.** Run `vpm`, open **[2] XRAY**, and select **[1] Install XRAY**.
2. On **Connection type**, select **VLESS REALITY Vision** or **VLESS XHTTP TLS H2** if you have one name. With two names, you can select **Both** and enter a separate name for each. Choose a type your [client](../../guides/clients.md) supports.
3. Enter the domain names and verify the IPv4 address against your provider's dashboard. Choose whether to block Russian IP addresses and domains. Blocking is enabled by default. Review the **Setup summary** and confirm. If VPM offers [automatic updates](settings.md#automatic), make your choice. VPM configures UFW.
4. On **Installation complete**, save one of the URLs shown for the built-in **Default** client. Use a **Subscription** URL to import the profiles together, or a VLESS URL for an individual profile. You can use the connection QR code if it fits in your terminal.
5. **On your device.** Import the connection link or subscription into your client app. For a subscription, refresh the profile list. Select the connection type you installed and connect.

**Check the result.** Check that traffic flows through the selected profile. In `vpm` → **[2] XRAY**, look at the service status. If the connection fails, [check DNS and the app's status](troubleshooting.md#panel).

## Clients, subscriptions, and routing {#clients}

Use **Connections and subscriptions** in XRAY to show Default's details again. Under **Client management**, select a client by name and number or add a new one. Save the individual URL, QR code, or subscription on the result screen. Use the selected client's actions to remove its access. Client changes restart Xray and may briefly interrupt connections. If XRAY is stopped, start it from its menu first.

A client uses the same identifier for both transports when both are installed. Keep links private. The starting policy for Russian IP addresses and domains is set during installation. Private address and BitTorrent restrictions apply in either mode. To route via a second server, see [Cascades](cascade.md). Use the [XRAY update](updates.md#xray) to maintain the core and geodata.

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/xray/](https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/xray/)

    [Terms of use for project materials](../../terms.md)
