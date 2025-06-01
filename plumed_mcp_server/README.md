# PLUMED2 MCP Server

A Model Context Protocol (MCP) server that provides AI assistants with powerful tools for generating, validating, and optimizing PLUMED input files for molecular dynamics simulations.

## Features

- **Input File Generation**: Generate complete PLUMED input files with collective variables, bias methods, and output configurations
- **Template System**: Access pre-defined templates for common simulation scenarios
- **Performance Optimization**: Get intelligent suggestions to optimize PLUMED performance
- **Syntax Validation**: Validate PLUMED syntax with detailed error reporting

## Project Structure

```
plumed_mcp_server/
├── main.py                 # MCP server entry point
├── tools/                  # MCP tool implementations
│   ├── generate_input.py   # Input file generation tool
│   ├── validate_syntax.py  # Syntax validation tool
│   ├── optimize_performance.py # Performance optimization tool
│   └── get_templates.py    # Template retrieval tool
├── logic/                  # Core business logic
│   ├── cv_generator.py     # Collective variable generation
│   ├── bias_generator.py   # Bias method generation
│   ├── output_generator.py # Output configuration generation
│   ├── syntax_parser.py    # PLUMED syntax parsing and validation
│   ├── performance_optimizer.py # Performance optimization logic
│   └── templates.py        # Template management
├── resources/              # MCP resource providers
│   └── plumed_resources.py # PLUMED documentation and best practices
└── tests/                  # Test suite
    ├── test_generate_input.py
    ├── test_validate_syntax.py
    ├── test_optimize_performance.py
    └── test_get_templates.py
```

## Available Tools

### 1. generate_plumed_input
Generate complete PLUMED input files based on simulation requirements.

### 2. validate_plumed_syntax
Validate PLUMED input syntax and check for common errors.

### 3. optimize_plumed_performance
Get performance optimization suggestions for PLUMED simulations.

### 4. get_plumed_template
Retrieve pre-defined or custom PLUMED templates.

## Testing

Run the test suite:

```bash
python -m pytest tests/ -v
```

All 33 tests should pass (100% success rate).

## Development

The server is built using the FastMCP framework and follows modular design principles for easy maintenance and extension.