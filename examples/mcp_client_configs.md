# MCP Client Configuration Examples

This document provides configuration examples for different MCP clients to use the PLUMED2 MCP Server.

## Claude Desktop Configuration

Add to your Claude Desktop configuration file:

**Location**: 
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Linux: `~/.config/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "plumed2": {
      "command": "python",
      "args": [
        "-m", "plumed_mcp_server.main"
      ],
      "cwd": "/path/to/plumed2-mcp-server/11",
      "alwaysAllow": [
        "generate_plumed_input",
        "validate_plumed_syntax", 
        "optimize_plumed_performance",
        "get_plumed_template"
      ]
    }
  }
}
```

## Cline (VS Code Extension) Configuration

Add to your Cline MCP settings:

**Location**: VS Code Settings → Extensions → Cline → MCP Settings

```json
{
  "mcpServers": {
    "plumed2": {
      "command": "python",
      "args": [
        "-m", "plumed_mcp_server.main"
      ],
      "cwd": "/path/to/plumed2-mcp-server/11",
      "alwaysAllow": [
        "generate_plumed_input",
        "validate_plumed_syntax", 
        "optimize_plumed_performance",
        "get_plumed_template"
      ]
    }
  }
}
```

## Continue.dev Configuration

Add to your Continue configuration file:

**Location**: `~/.continue/config.json`

```json
{
  "mcpServers": {
    "plumed2": {
      "command": "python",
      "args": [
        "-m", "plumed_mcp_server.main"
      ],
      "cwd": "/path/to/plumed2-mcp-server/11",
      "alwaysAllow": [
        "generate_plumed_input",
        "validate_plumed_syntax", 
        "optimize_plumed_performance",
        "get_plumed_template"
      ]
    }
  }
}
```

## Generic MCP Client Configuration

For any MCP-compatible client:

```json
{
  "mcpServers": {
    "plumed2": {
      "command": "python",
      "args": [
        "-m", "plumed_mcp_server.main"
      ],
      "cwd": "/absolute/path/to/plumed2-mcp-server/11",
      "env": {
        "PYTHONPATH": "/absolute/path/to/plumed2-mcp-server/11"
      },
      "alwaysAllow": [
        "generate_plumed_input",
        "validate_plumed_syntax", 
        "optimize_plumed_performance",
        "get_plumed_template"
      ]
    }
  }
}
```

## Configuration Notes

### Important Path Settings

1. **Replace `/path/to/plumed2-mcp-server/11`** with your actual installation path
2. Use **absolute paths** for better reliability
3. Ensure the path points to the directory containing `plumed_mcp_server/`

### Windows Path Examples

```json
{
  "cwd": "C:\\Users\\YourName\\plumed2-mcp-server\\11"
}
```

### macOS/Linux Path Examples

```json
{
  "cwd": "/home/username/plumed2-mcp-server/11"
}
```

### Virtual Environment Support

If using a Python virtual environment:

```json
{
  "command": "/path/to/venv/bin/python",
  "args": [
    "-m", "plumed_mcp_server.main"
  ],
  "cwd": "/path/to/plumed2-mcp-server/11"
}
```

### Troubleshooting

1. **Server not starting**: Check that Python path and working directory are correct
2. **Import errors**: Ensure all dependencies are installed (`pip install -r requirements.txt`)
3. **Permission issues**: Make sure the Python executable and script files are accessible
4. **Path issues**: Use absolute paths instead of relative paths

### Testing Configuration

After adding the configuration:

1. Restart your MCP client
2. Try asking: "Generate a simple PLUMED input file for distance calculation"
3. The AI should use the PLUMED2 MCP tools to respond

### Available Tools Verification

You can verify the tools are loaded by asking the AI:
"What PLUMED tools are available?"

The AI should mention these tools:
- `generate_plumed_input`
- `validate_plumed_syntax`
- `optimize_plumed_performance`
- `get_plumed_template`