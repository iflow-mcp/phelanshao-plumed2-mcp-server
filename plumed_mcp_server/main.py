from fastmcp import FastMCP

# Create MCP server instance
# The name "PLUMED2 MCP Server" will be used to identify this server.
mcp = FastMCP(name="PLUMED2 MCP Server", instructions="PLUMED2 input generation and optimization server.")

# Import and register tools
from .tools.get_templates import get_plumed_templates
from .tools.validate_syntax import validate_plumed_syntax
from .tools.generate_input import generate_plumed_input
from .tools.optimize_performance import optimize_plumed_performance

# Register functions as MCP tools
# The tool name in MCP will be "get_plumed_templates" (derived from the function name).
# The input schema will be inferred from the function's type hints and docstring.
mcp.tool()(get_plumed_templates)
mcp.tool()(validate_plumed_syntax)
mcp.tool()(generate_plumed_input)
mcp.tool()(optimize_plumed_performance)

# Import and register resources
from .resources.plumed_resources import plumed_documentation_resource, best_practices_resource

# Register functions as MCP resources
# Parameters in URI templates (like {action_name}) will be passed to resource functions
mcp.resource("plumed://docs/{action_name}")(plumed_documentation_resource)
mcp.resource("plumed://best_practices/{scenario}")(best_practices_resource)

# Additional tools and resource definitions will be added here in the future

if __name__ == "__main__":
    # Run server, using STDIO transport by default
    # For development, you might run this with: fastmcp dev main.py
    # Or for basic execution: fastmcp run main.py
    # Or directly: python main.py
    mcp.run()