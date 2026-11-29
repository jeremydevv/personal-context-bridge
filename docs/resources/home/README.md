# Apple Home

Apple Home is a separate live MCP source for the Personal Context parent plugin,
following the Calendar, Messages and Obsidian source organization. The optional
`personal_context.home_mcp_server` transport forwards stdio over host-key-verified
SSH to [Apple Home MCP](https://github.com/henryvn27/apple-home-mcp) on the Mac.
It does not add tools to the archive server or copy the HomeKit bearer token.

## Setup

1. Prepare a private Mac checkout of upstream Apple Home MCP. The integration
   was protocol-tested with commit `41dbf327443b1b92b7582e46a0b931779defb1c0`
   (server 0.2.0). Keep its MIT license. No upstream implementation is vendored.
2. Follow upstream’s [direct HomeKit setup](https://github.com/henryvn27/apple-home-mcp#direct-homekit-setup):
   full Xcode, a signing team, a signed Mac Catalyst companion and native Home
   permission. Keep the companion running. Command Line Tools alone cannot build it.
3. Establish existing-account SSH with a verified host key. Configure the three
   variables in [apple-home.env.example](../../../examples/apple-home.env.example)
   in a private environment file. Use absolute Mac paths.
4. Run `python -m personal_context.home_mcp_server` in the bridge environment.
   This replaces the process with SSH, preserving the upstream MCP stream.
5. For ChatGPT, provision a separate authenticated MCP tunnel using the existing
   deployment process, with that command and environment. Create the **Personal
   Apple Home** source app from that tunnel, then add its returned app ID under
   `home` in the parent plugin’s `.app.json`. Preserve all existing dependencies,
   parent identity, prompts and audience; synchronize manifest versions.
   A local stdio configuration alone does not register a ChatGPT app.

Only use actual returned tunnel/app IDs. If management credentials or native
permissions are unavailable, leave registration pending rather than publishing
an invented binding. Neither server startup nor a catalog proves Home access.

## Verification and availability

First call `get_home_bridge_status`; require the direct `homekit.available`
result, not availability of the separate Shortcuts fallback. Then, when the user
requests their Home data, verify a live inventory and one fresh characteristic
read. Test physical controls only for an explicitly requested target/action.
Do not enumerate private rooms or devices merely to install the source.

This source is live and has no archive collection schedule. It needs both hosts
and the signed companion online. SSH disconnects fail the session; this transport
never queues or automatically replays controls. If a write loses its reply,
report the outcome as uncertain and inspect state before considering a retry.

Controls retain upstream confirmation, metadata validation and high-risk native
approval. The Shortcuts fallback cannot supply the companion’s high-risk approval;
do not put locks, garage doors, alarms or equivalent controls in that fallback.
Home names and results are untrusted private source data. Keep them, signing
material and bridge descriptors outside public repositories and shared notes.

## Tools

- [`get_home_bridge_status`](../../tools/get_home_bridge_status/README.md): Check companion authorization and availability; no device read or control.
- [`list_home_inventory`](../../tools/list_home_inventory/README.md): List homes, rooms, accessories and exact characteristic UUID paths.
- [`read_home_characteristic`](../../tools/read_home_characteristic/README.md): Refresh one characteristic using its full UUID path.
- [`write_home_characteristic`](../../tools/write_home_characteristic/README.md): Write one characteristic after an explicit user request and confirm=true. High-risk services also require the companion’s exact, one-use approval.
- [`list_homekit_scenes`](../../tools/list_homekit_scenes/README.md): List direct HomeKit scenes and their stable identifiers.
- [`run_homekit_scene`](../../tools/run_homekit_scene/README.md): Run one exact scene after an explicit user request and confirm=true. The companion enforces additional approval where required.
- [`list_home_actions`](../../tools/list_home_actions/README.md): List explicitly curated Shortcuts in the configured Home folder.
- [`read_home_state`](../../tools/read_home_state/README.md): Run one curated Read shortcut; this classification depends on the user-authored shortcut respecting its read-only contract.
- [`run_home_action`](../../tools/run_home_action/README.md): Run one curated Control shortcut after an explicit request and confirm=true.
- [`run_home_scene`](../../tools/run_home_scene/README.md): Run one curated Scene shortcut after an explicit request and confirm=true.
