---
title: "VPS PREMIUM MANAGER"
description: "Compare three profiles for your VPS, check Ubuntu requirements, and learn how a subscription to VPS PREMIUM MANAGER by xPROMSx works."
hide:
  - navigation
  - toc
---

<div class="vpm-hero" markdown>

<div markdown>

:lucide-crown: VPS PREMIUM MANAGER
{ .vpm-brand }

# Three projects. One manager.

Install and update server software on your own VPS from a single menu in English or Russian.

[What's included](#included){ .md-button }
[Subscription details](#subscription){ .md-button }

</div>

![](../assets/vpm.png)

</div>

## Which profile fits your needs? {#profiles}

<div class="grid cards vpm-profiles" markdown>

-   :lucide-panels-top-left:

    **3X-UI AUTO NGINX**

    Manage connections in the 3X-UI web panel. This profile includes Xray, Nginx, AdGuard Home, and backup and restore tools.

-   :lucide-terminal:

    **XRAY AUTO LITE**

    Configure Xray and Nginx in the terminal. This lightweight setup runs without a web panel or its database.

-   :lucide-send:

    **Telegram Web Proxy Manager**

    Run your own Telegram Web Proxy with Telemt, either on its own or alongside AUTO NGINX or LITE.

</div>

Choose **one primary profile** per clean VPS. One subscription gives you access to all three.

### Compare profiles

| Goal | Profile | Interface |
| --- | --- | --- |
| Manage Xray clients in your browser | AUTO NGINX | Use the 3X-UI web panel |
| Manage Xray over SSH | LITE | Use the terminal without a web panel |
| Run a standalone Telegram proxy or add one to AUTO NGINX or LITE | TWPM | TWPM menu. No 3X-UI panel required |

## What's included in Premium {#included}

VPS PREMIUM MANAGER by xPROMSx runs directly on your server. After setup, type `vpm` in your VPS terminal to open the menu.

- **Setup and maintenance.** Choose a language, install a profile, and manage its components.
- **Updates.** See which version you have, check for updates, and install them from the menu.
- **Telegram activation.** Activate the manager through the bot. The manager checks whether you still have access.
- **Private community.** Browse guides and resources, ask questions, and suggest improvements.

### What stays free?

[3X-UI AUTO NGINX](../start.md), [XRAY AUTO LITE](../guides/xray-auto-lite.md), and [Telegram Web Proxy Manager](../guides/telegram-web-proxy.md) keep their standalone installers and existing features. A subscription gives you the shared management interface and access to the private community.

## Is your VPS compatible? {#requirements}

**Start with a clean VPS.** You can't install Premium over an existing setup or migrate your settings automatically.

- Ubuntu 24.04 LTS or Ubuntu 26.04 LTS on amd64 (x86_64).
- SSH access as `root`.
- Domains as required by your chosen profile.
- A Telegram account, an active subscription, and private group membership for activation.

## How to get started after launch {#start}

1. Subscribe through Tribute.
2. Join the private Telegram group.
3. Open the “Getting started” section in the group.
4. Follow the link to the official bot.
5. Get the installation command.
6. Connect to your clean VPS over SSH as `root`, run the command, and enter the one-time code from the bot.
7. Choose a profile and finish setup.

To verify the installation, run `vpm` again on your VPS and check the installed version.

## Subscription details {#subscription}

**We're getting Premium ready for launch.** Once it launches, you'll find current pricing and terms on Tribute. You pay for your VPS and domains separately.

After you subscribe, join the private Telegram group and activate the manager through the bot. During the beta, you can use one subscription on multiple VPS instances you own. There's no separate server limit during this period.

When access expires, you lose access to the manager and updates. Your data stays on the server, and running services keep working. Renew your subscription and restore your group membership. If your registration is still valid, you won't need to activate again.

## Frequently asked questions {#faq}

??? question "How is Premium different from the free projects?"
    You get one menu for setup, maintenance, and updates, plus access to the private community. The standalone installers stay free.

??? question "Which profile should I choose?"
    Choose AUTO NGINX for a web panel or LITE to manage Xray from the terminal. For Telegram, use TWPM on its own or alongside either profile.

??? question "Which operating systems are supported?"
    A clean installation of Ubuntu 24.04 LTS or 26.04 LTS on amd64 (x86_64).

??? question "Do I need my own VPS?"
    Yes. You need SSH access as `root`. Hosting costs are separate.

??? question "Do I need a domain?"
    Domain requirements, including how many you need, vary by profile. Check them before you install.

??? question "Can I use my subscription on multiple servers?"
    Yes. During the beta, there's no separate limit on the number of VPS instances you own.

??? question "Can I install Premium over an existing setup?"
    No. You need a clean VPS. There's no automatic migration. You can activate the manager again after reinstalling.

??? question "How do I get an activation code?"
    Open the official bot from the “Getting started” section of the private group to get a one-time code.

??? question "What happens when my subscription expires?"
    You lose access to the manager and updates. Your data stays on the VPS, and your services keep running.

??? question "How do I regain access?"
    Renew your subscription and restore your group membership. If your registration is still valid, open the manager as usual.

??? question "How do I update the manager?"
    Run `vpm` on your VPS, check for updates, and start the update from the menu.

??? question "Where can I get help?"
    Browse guides and discussions in the private Telegram group or ask a question there.

## Ready to plan your setup?

Choose a profile for your server and check whether your VPS meets the requirements for Premium.

[Check VPS requirements](#requirements){ .md-button }

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/premium/](https://xpromsx.github.io/3x-ui-auto-nginx/premium/)

    [Terms of use for project materials](../terms.md)
