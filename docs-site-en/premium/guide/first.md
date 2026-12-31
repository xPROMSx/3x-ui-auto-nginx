---
title: "How to install VPM and connect a phone"
description: "Set up XRAY on a fresh VPS, activate VPM, scan a QR code, test the connection, and save a backup."
tags:
  - VPM
hide:
  - tags
---

# How to install VPM and connect a phone {.vpm-guide}

[VPM guide](index.md) · [Premium overview](../index.md)

For your first connection, use **XRAY**. You'll need a computer for setup, a phone, and one domain name. At the end, scan the QR code and check that the proxy works.

**Prefer a dashboard in your browser?** Install [3X-UI](3x-ui.md#install) instead of XRAY after activation. You'll need two names. If you only need a [Telegram proxy](telegram.md#install), go straight to that guide after activation.

Already have a working server? Read about [transferring AUTO clients](transfer.md#auto) or [moving an existing VPM setup](backup.md#migrate) before reinstalling anything.

## 1. Prepare a VPS and a domain name {#prepare}

1. **At your hosting provider**, choose a fresh Ubuntu 24.04 or 26.04 LTS VPS with amd64 (x86_64), a public IPv4 address, and SSH access. TCP ports 80 and 443 must be free and reachable from the internet.
2. **On your computer**, [connect over SSH](../../guides/vps-domain.md#4-connect-to-your-vps). If your provider gave you an account with sudo access, run `sudo -i`. Skip this if you signed in as root.
3. **In your DNS dashboard**, [create one A record](../../guides/vps-domain.md#create-a-records) for an unused name on your domain. For example, for `edge.example.com` enter `edge` and the public IPv4 of your VPS. Use your own domain. In Cloudflare, select **DNS only**. IPv4 is enough for this example.

**Check the result.** [Look up the name](troubleshooting.md#dns) from your computer. The address should match your VPS IPv4. If you see an old address, wait for DNS to update.

## 2. Install and activate VPM {#activate}

You pay for the VPS and domain separately. Before subscribing to Premium, you can [test the connection for free](setup.md#test) on a fresh VPS. Finish the test before installing VPM.

1. **In Telegram**, [subscribe to Premium](../index.md#subscription), join the private group, and send `/start` to [@VPManagerApp](https://t.me/VPManagerApp) with the same account. Select a language. [Paid but can't access VPM?](troubleshooting.md#payment)
2. **In the bot**, select **🚀 Install or update** → **📋 Copy command**. Paste the command in your VPS terminal, press Enter, and select a language.
3. **When the terminal asks for a code**, select **🔑 Get activation code** → **📋 Copy code** in the bot. Paste the code in the terminal and press Enter. Your input is hidden. The code works once and expires in 5 minutes. [Code rejected?](troubleshooting.md#activation)
4. **In the terminal**, run `vpm` after installation. Check that the main menu shows **Access** as **Verified**. You can now install apps.

## 3. Install XRAY {#install}

If VPM was already installed, [prepare a domain name](#prepare) first. Use a VPS without 3X-UI.

1. Enter `2` in the main menu and press Enter to open **XRAY**. Select **[1] Install XRAY**.
2. Choose **VLESS REALITY Vision**. Enter the full name you prepared in step 1. Check the IPv4 address against your VPS.
3. XRAY blocks Russian IP addresses and domains by default. Disable blocking if you want to reach these sites through the proxy. [You can change this later](xray.md#routing).
4. Review the **Setup summary** and confirm. VPM configures the UFW firewall. If prompted, choose whether to enable [automatic Ubuntu updates](settings.md#automatic).

**Ready to connect.** You'll see the **Main subscription (RAW)** for **Default**. This is your personal connection link. Your Premium subscription is already active. No additional payment is needed.

## 4. Connect your phone and test the connection {#connect}

1. **In the terminal**, select **[1] Show QR code**. If you've left the menu, [open the Default client](xray.md#links).
2. **On your phone**, install [Happ](https://happ.info/), tap **+**, and scan the code on your computer screen. Refresh the subscription, select the connection, and turn it on. Keep the link and QR code private.
3. Visit a site you can access through the proxy. Check that Happ shows an active connection and the traffic counters increase. [Troubleshoot a connection](troubleshooting.md#xray).

[Save a backup on your computer](backup.md#create). To share access with someone else, [create a separate client](xray.md#clients). You can then revoke their access without affecting yours.

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/first/](https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/first/)

    [Terms of use for project materials](../../terms.md)
