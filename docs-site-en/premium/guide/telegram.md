---
title: "Telegram Proxy"
description: "The web proxy gives Telegram a dedicated HTTPS connection through your VPS. Opening the same domain name in a browser loads a website. Telegram needs the private connection link. Availability depends on your network and the route to the server."
---

# Telegram Proxy {.vpm-guide}

[VPM guide](index.md) · [Premium overview](../index.md)

The web proxy gives Telegram a dedicated HTTPS connection through your VPS. Opening the same domain name in a browser loads a website. Telegram needs the private connection link. Availability depends on your network and the route to the server.

## Install and connect Telegram {#install}

Use an [activated VPM](setup.md#activate) and a dedicated name such as `tg.example.com`. In your [DNS dashboard](setup.md#choose-apps), give it one A record with the VPS's public IPv4 address. If IPv6 works, you can add an [AAAA record](settings.md#network). Check that TCP/80 and TCP/443 are reachable for the website and certificate setup.

1. **VPS terminal, root.** Run `vpm`, open **[3] Telegram Proxy**, and select **[1] Install Telegram Proxy**. Enter the name you prepared. If VPM cannot detect your public IPv4 address, look it up in your provider's dashboard and enter it manually.
2. On **Connection to Telegram**, press Enter for a direct connection. If you have your own SOCKS5 proxy for the VPS to reach Telegram, enter it as `host:port`. VPM checks connectivity through it before installing.
3. Review **Setup summary** and confirm. For the first app, VPM may offer [automatic Ubuntu updates](settings.md#automatic). Save the web link somewhere private. VPM displays a QR code if the terminal has room. To retrieve the link later, use **[3] Telegram Proxy** → **[1] Connection link and QR code**.
4. **On your device.** Open the private link in Telegram or scan the QR code. Confirm adding the proxy and enable it in Telegram's proxy settings.

**Check the result.** Telegram should show the proxy as connected. Try sending a message. In a regular browser, verify that the HTTPS website loads. If the site loads but Telegram is still waiting, check the current link in VPM and the Telegram Proxy service status. For domain or certificate errors, see [DNS troubleshooting](troubleshooting.md#dns). For maintenance, see [updating Telegram Proxy](updates.md#telegram).

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/telegram/](https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/telegram/)

    [Terms of use for project materials](../../terms.md)
