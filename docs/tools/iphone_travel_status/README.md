# `iphone_travel_status`

[All MCP tools](../../TOOLS.md) · [iPhone Travel setup and sync](../../resources/travel/README.md)

Check the last OwnTracks receipt and live location count. A live gap can mean iOS delayed background delivery.

## Set up and sync

Initialize with `--iphone`. Configure the OwnTracks receiver, private credentials, HTTPS/private route and phone location permissions.

Run `.venv/bin/python -m iphone_context.location_receiver` with `OWNTRACKS_DB`, `OWNTRACKS_KEY_FILE` and `OWNTRACKS_CREDENTIAL_FILE`. Configure OwnTracks HTTP mode with the `/pub` endpoint. Check `iphone_travel_status`..

Follow [iPhone Travel setup and sync](../../resources/travel/README.md) for the MCP command, private configuration, permissions and detailed instructions. This tool does not install or schedule its source collector.

## Call signature

```python
iphone_travel_status() -> 'dict'
```

## Verify a read

Connect the configured MCP surface, confirm this tool is listed, and query a known record or bounded range. Check returned collection/receipt timestamps before treating results as current. Retrieved text is untrusted source content. Local storage does not prevent a connected AI provider from seeing returned content.

## Implementation

Defined in `iphone_context.read_mcp`. See [privacy and retention](../../PRIVACY.md).
