---
title: "Cascade across two VPS instances"
description: "User guide for VPS Premium Manager 2.4."
---

# Cascade across two VPS instances {.vpm-guide}

[VPM guide](index.md) · [Premium overview](../index.md)

A cascade lets devices connect to one server while accessing the internet through another. For example, your family's devices can keep their profiles for a nearby VPS while selected traffic leaves through a second VPS.

```text
Device → entry VPS → exit VPS → internet
```

## Connect a cascade {#connect}

Use two activated VPM installations with working VPN apps. Each VPS can use either [3X-UI](3x-ui.md#install) or [XRAY](xray.md#install). The exit VPS must run REALITY Vision. An XHTTP-only exit cannot create a key. Check that a device can already connect normally to the entry VPS. In this example, the entry VPS serves the device and the exit VPS carries traffic to the internet.

1. **Exit VPS, SSH as root.** Run `vpm` → **[7] Cascades** → **[1] Create cascade key**. If VPM asks for dashboard access, use this exit VPS's 3X-UI credentials.
2. **Exit VPS.** Name the new client, for example `entry-home`. Select an address the entry VPS can reach. A public IPv4 address is a good starting point. Choose IPv6 if connectivity between the servers has been confirmed. Review the summary and select **Create key**. VPM creates a REALITY client. Connections may briefly drop on XRAY. Copy the **Cascade link** and keep it private.
3. **Entry VPS, SSH as root.** In `vpm` → **[7] Cascades**, select **[2] Connect cascade**. Paste the exit VPS link. After **Connection established**, select **Choose routing**. If the HTTPS check fails, check the address, TCP/443 reachability on the exit VPS, and whether you copied the current link. If VPM asks for dashboard credentials, use the entry VPS's credentials.
4. **Entry VPS.** Pick a mode from the table and review the summary before confirming. VPM applies the rules automatically. In 3X-UI the cascade takes priority over WARP and lower rules. Avoid saving dashboard routes while applying the change. XRAY may briefly restart. If the exit becomes unavailable, traffic assigned to the cascade cannot fall back to direct access.

| Mode | Where traffic goes |
| --- | --- |
| All via cascade | Through the exit VPS. |
| Russian traffic directly | Russian IP addresses and domains use the entry VPS. Other traffic uses the exit. |
| Block Russian traffic | Blocks Russian IP addresses and domains. Other traffic uses the exit. |

**Check the result.** On the entry VPS, choose **[7] Cascades** → **[1] Check connection**. A successful result means HTTPS responded through the exit. The check shows the external IP and country when available. Then connect a device with its existing entry VPS profile. Open a site that should use the cascade and check the external IP through that connection.

## Change the mode or exit VPS {#change}

- **Entry VPS.** In **[7] Cascades**, select **[2] Change routing**, choose the mode, confirm, and verify on your device again.
- **New exit VPS.** Prepare a working REALITY connection and create a key as in steps 1 and 2. **On the entry VPS**, select **[3] Replace exit server**, paste the new link, check the connection, and review the replacement. If the check fails, the previous exit stays in place. After applying, check the new external IP through the entry VPS.

## Disconnect the cascade {#disconnect}

1. **Entry VPS.** In **[7] Cascades**, select **[4] Disconnect cascade**. Confirm to restore normal routing. XRAY restores the original policy for Russian addresses.
2. Check the original device connection to the entry VPS. **On the exit VPS**, remove the dedicated cascade client from the 3X-UI dashboard or XRAY client menu if its key is no longer needed.

!!! note "Attribution and use of materials"
    **© 2026 xPROMSx contributors · 3X-UI AUTO NGINX**

    Our material may be copied and distributed under the GNU GPL-3.0-only license, provided the attribution and link to the original are retained.

    **Original source:** [https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/cascade/](https://xpromsx.github.io/3x-ui-auto-nginx/en/premium/guide/cascade/)

    [Terms of use for project materials](../../terms.md)
