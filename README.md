# dollar2won-mcp

An [MCP (Model Context Protocol)](https://modelcontextprotocol.io/) server that converts USD amounts to Korean Won (KRW).

## Tools

### `dollar_to_won`

Convert a USD amount to KRW using a specified exchange rate.

| Parameter | Type  | Required | Description                                |
|-----------|-------|----------|--------------------------------------------|
| `dollar`  | float | Yes      | Amount in US dollars                       |
| `rate`    | float | No       | Exchange rate (KRW per USD). Default: 1450 |

**Returns:** Converted amount in Korean Won (float).

## Usage

### Via uv (recommended)

Add the following to your MCP client configuration (e.g., Claude Desktop):

```json
{
  "mcpServers": {
    "dollar2won": {
      "command": "uv",
      "args": [
        "run",
        "--directory",
        "/path/to/dollar2won-mcp",
        "dollar2won-mcp"
      ]
    }
  }
}
```

Replace `/path/to/dollar2won-mcp` with the actual path to this folder.

## Development

```bash
uv sync
uv run dollar2won-mcp
```

## License

MIT
