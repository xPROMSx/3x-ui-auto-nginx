---
title: "Install and activate VPM"
description: "VPS Premium Manager 2.4."
---

# Install and activate VPM {.vpm-guide}

[VPM guide](index.md) · [Premium overview](../index.md)

A subscription includes all four apps, VPM updates, and access to the private Telegram group. The VPS and domain are purchased separately. If VPM is already active, [choose an app](#choose-apps). If you have an existing installation, read [the migration requirements](#migration) first.

## Prepare your VPS and activate VPM {#activate}

Use a clean, dedicated VPS running **Ubuntu 24.04 or 26.04 LTS** on **amd64** with a public IPv4 address. A VPS is a rented server. Install VPM in the server's terminal over SSH. Activation itself requires no domain name.

1. **Telegram.** [Subscribe to Premium](../index.md#subscription) and join the private group with the same Telegram account. Open [@VPManagerApp](https://t.me/VPManagerApp), send `/start`, and select a language.
2. **VPS terminal.** [Connect over SSH](../../guides/vps-domain.md#4-connect-to-your-vps). If your provider gave you a regular account with sudo access, run `sudo -i` to open Bash as root. Skip this command if you logged in as root. If your minimal image lacks curl or root certificates, run `apt-get update && apt-get install -y curl ca-certificates` as root.
3. **VPM Assistant.** Select **Install on your VPS** → **Copy command**.
4. **In the VPS terminal**, paste the command, press Enter, and choose the Manager language. If verification of the downloaded file fails, copy a fresh command from the bot.
5. **Wait for the terminal prompt.** In the bot, select **Get activation code** → **Copy code**.
6. **VPS terminal.** Paste the code into the terminal and press Enter. The terminal hides your input. Each code works once and expires after 10 minutes. If it is rejected, [get a fresh code](troubleshooting.md#activation).
7. **VPS terminal.** When installation succeeds, run this command.

    ```bash
    vpm
    ```

    Check that the main menu lists the apps and shows **Access** as **Verified**. Use the same command whenever you return. Select **[9] Change language** to change the Manager language, or use `/language` in the bot.

## Choose apps and prepare domain names {#choose-apps}

Use **3X-UI** to manage users and connections in a browser. It includes Xray, which handles the connections. **XRAY** runs without a web dashboard and is a good fit for terminal-based management or a VPS with less memory.

Choose either 3X-UI or standalone XRAY on each VPS. Telegram Proxy and AdGuard Home can run alone, alongside each other, or with either option. You can install them in any order.

You can register a single domain such as `example.com` and create a separate subdomain for each role. Enter full names such as `panel.example.com`. Use an available name for each role.

| App | Names required | Example |
| --- | --- | --- |
| [3X-UI](3x-ui.md#install) | Two | `panel.example.com`, `edge.example.com` |
| [XRAY](xray.md#install) | One for REALITY or XHTTP, two for both | `vision.example.com`, `http.example.com` |
| [Telegram Proxy](telegram.md#install) | One | `tg.example.com` |
| [AdGuard Home](adguard.md#install) | One | `dns.example.com` |

In your DNS dashboard, [create A records](../../guides/vps-domain.md#create-a-records) with your VPS's public IPv4 address. For direct access in Cloudflare, select **DNS only**. Start with IPv4 and leave AAAA records empty. Telegram Proxy and AdGuard Home require a single A record and no AAAA record. See [IPv6 requirements](settings.md#network) for 3X-UI and XRAY.

## Move from VPM 1.x or a free project {#migration}

Prepare a clean Ubuntu installation for VPM 2.x. Upgrading in place from VPM 1.x or an existing free installation and importing their archives are unsupported. Save the data you need off the old VPS and set up new apps and clients on the clean system. If you need your old connections during the changeover, you can keep the old VPS running while testing the new one on different names.

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/setup/](https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/setup/)

    [Terms of use for project materials](../../terms.md)
