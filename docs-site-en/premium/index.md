---
title: "VPS PREMIUM MANAGER"
description: "Manage your VPS with one tool from xPROMSx. Explore Premium benefits, see what's planned, and check what you'll need to get started."
hide:
  - navigation
  - toc
---

<div class="vpm-hero" markdown>

<div markdown>

:lucide-crown: VPS PREMIUM MANAGER
{ .vpm-brand }

# A new level of VPS management.

VPS PREMIUM MANAGER brings 3X-UI AUTO NGINX, XRAY AUTO LITE, and Telegram Web Proxy Manager together in one evolving ecosystem.

One subscription gives you access to Premium features, major updates, and a private community.

- Exclusive Premium features
- Get major updates first
- Help shape the product
- A private community, guides, and technical support

[Premium benefits](#benefits){ .md-button }
[How to join](#join){ .md-button }

</div>

![](../assets/vpm.png)

</div>

## One ecosystem. Three technology foundations. {#foundations}

<span id="profiles"></span>VPS PREMIUM MANAGER builds on three projects from xPROMSx. Each serves a different purpose, and together they form the foundation of one platform for managing your VPS.

<div class="grid cards vpm-foundations" markdown>

-   :lucide-panels-top-left:

    **3X-UI AUTO NGINX**

    The 3X-UI web panel, Xray, Nginx, backup tools, and AdGuard Home.

-   :lucide-terminal:

    **XRAY AUTO LITE**

    A lightweight Xray and Nginx setup you manage from the terminal without a web panel.

-   :lucide-send:

    **Telegram Web Proxy Manager**

    Your own Telegram Web Proxy powered by Telemt. Run it on its own or integrate it with a compatible setup.

</div>

<div class="vpm-open" markdown>

**The standalone projects remain free and open source.** You can install [3X-UI AUTO NGINX](../start.md), [XRAY AUTO LITE](../guides/xray-auto-lite.md), and [Telegram Web Proxy Manager](../guides/telegram-web-proxy.md) without a subscription.

Premium adds a unified manager, exclusive features, early access to major updates, and a private community.

</div>

## What Premium gives you {#benefits}

<div class="grid cards vpm-benefits" id="included" markdown>

-   :lucide-terminal: **One manager**

    Run `vpm` on your VPS to install and manage components and check for updates. The menu is available in English and Russian.

-   :lucide-key-round: **One subscription**

    Your subscription covers the entire VPS PREMIUM MANAGER ecosystem. You don't need separate plans for each project.

-   :lucide-send: **Access through Telegram**

    Use VPM Assistant, the official Telegram bot, to activate the manager and check your access.

-   :lucide-arrow-up-circle: **Major updates**

    Subscribers get first access to major updates and new Premium features.

-   :lucide-messages-square: **A voice in development**

    Share ideas, discuss new features, and help us decide what to improve first.

</div>

## Where Premium is headed {#roadmap}

We're expanding what you can manage on your VPS and making it easier to work with individual components. Community feedback helps guide that work.

<div class="vpm-roadmap" markdown>

**On the roadmap** · These improvements are planned for future releases.

1. **Independent component management.** We plan to let you install and remove 3X-UI AUTO NGINX, XRAY AUTO LITE, Telegram Web Proxy Manager, and AdGuard Home individually without rebuilding your VPS. Compatibility requirements will still apply.
2. **Easier server cascades.** We want to simplify how you link multiple servers, including setups built on 3X-UI AUTO NGINX and XRAY AUTO LITE.
3. **Guides and a knowledge base.** We plan to bring practical guides, tested configurations, and recommendations together in one place for community members.
4. **Up-to-date settings.** We'll work with the community to find settings that fit different networks and clients as protocols and available technologies evolve.
5. **Community-driven improvements.** We'll use your feedback and suggestions to develop new features and refine existing ones.

</div>

Subscribers help shape priorities. The project team makes the final decisions about what to build.

## More than a manager. A private community. {#community}

Premium includes access to a private Telegram community for VPS PREMIUM MANAGER users. Members can:

- Browse practical guides and step-by-step instructions.
- Discuss current configurations.
- Find settings that work for different environments.
- Share experiences and get technical support.
- Discuss new features.
- Suggest ways to improve the platform.

## How to get started {#join}

<span id="start"></span>Once subscriptions open, follow these steps to get started with VPS PREMIUM MANAGER. First, [check the VPS requirements](#requirements).

1. Subscribe through Tribute.
2. Join the private Telegram group.
3. Open the pinned “Getting started” section.
4. Follow the link to **VPM Assistant**, the official Telegram bot.
5. Get a single installation command. It automatically verifies the bootstrap script's SHA-256 checksum. You don't need to enter it yourself.
6. Connect to your clean VPS over SSH as `root` and run the command.
7. **When the terminal prompts you for an activation code**, get a one-time code from the bot and enter it in the terminal.
8. Finish setup. Run `vpm` on your VPS and confirm that the manager menu opens.

## VPS requirements {#requirements}

**Start with a clean VPS.** Premium doesn't automatically migrate existing configurations.

- Ubuntu 24.04 LTS or Ubuntu 26.04 LTS.
- An amd64 (x86_64) processor.
- SSH access as `root`.
- Domains as required by the components you use.
- A Telegram account.
- An active subscription and private group membership for activation.

**Compatibility.** You can't currently install 3X-UI AUTO NGINX and XRAY AUTO LITE together on the same VPS. Telegram Web Proxy Manager can run on its own or integrate with compatible setups.

## Subscription terms {#subscription}

**We're preparing to open subscriptions.** Current pricing and terms will be available on Tribute at launch. You pay for your VPS and domains separately.

During the beta, you can use one subscription on multiple VPS instances you own. There's no separate limit on the number of servers during this period.

When your subscription expires, you lose access to the manager and updates. Your data stays on the VPS, and running services keep working.

Access returns when you renew your subscription and restore your group membership. If your installation is still registered, you won't need to activate it again.

## Frequently asked questions {#faq}

??? question "What is VPS PREMIUM MANAGER?"
    It's a tool from xPROMSx that runs on your VPS and helps you install, maintain, and update server components.

??? question "How does Premium differ from the free projects?"
    Premium includes a unified menu, exclusive features, early access to major updates, and a private community. Standalone installers remain free.

??? question "Is this one product or three separate plans?"
    It's one product with one subscription for the entire ecosystem.

??? question "Which projects are part of the ecosystem?"
    3X-UI AUTO NGINX, XRAY AUTO LITE, and Telegram Web Proxy Manager.

??? question "What kind of VPS do I need?"
    Start with a clean installation of Ubuntu 24.04 LTS or 26.04 LTS on amd64 and SSH access as `root`. See the [full requirements](#requirements).

??? question "Can I install all the components together?"
    No. You can't currently run 3X-UI AUTO NGINX and XRAY AUTO LITE on the same VPS. Telegram Web Proxy Manager works on its own or with a compatible setup.

??? question "Can I install Premium over an existing setup?"
    No. You need a clean VPS. There's no automatic migration.

??? question "How do I get an activation code?"
    Wait for the terminal prompt. Then get a one-time code from VPM Assistant and enter it in the same terminal.

??? question "What happens when my subscription expires?"
    You lose access to the manager and updates. Your data stays on the VPS, and your services keep running.

??? question "How do I regain access?"
    Renew your subscription and restore your group membership. You won't need to activate again if your registration is still valid.

??? question "How do I update the manager?"
    Run `vpm` on your VPS, check for updates, and start the update from the menu.

??? question "Where can I get technical support?"
    Ask in the private Telegram group. You'll also find guides and discussions about configurations there.

<div class="vpm-closing" markdown>

## Help shape VPS PREMIUM MANAGER

One ecosystem, exclusive features, and a community that helps shape the product. We're getting ready to open subscriptions.

[Subscription terms](#subscription){ .md-button }

</div>

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/premium/](https://xpromsx.github.io/3x-ui-auto-nginx/premium/)

    [Terms of use for project materials](../terms.md)
