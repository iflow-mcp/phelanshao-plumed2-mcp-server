# These are placeholder implementations that will later provide actual documentation and best practices through context7 integration.

async def plumed_documentation_resource(action_name: str | None = None) -> dict:
    """
    Provides documentation for specific PLUMED actions.
    URI format: plumed://docs/{action_name}
    """
    if not action_name:
        return {
            "status": "error",
            "message": "Need to specify action_name to query documentation. Example: plumed://docs/DISTANCE",
            "available_actions_info": "Future versions will provide available action lists or fuzzy search through context7."
        }
    
    # For now, return a placeholder response
    return {
        "action_name": action_name,
        "status": "pending_implementation",
        "message": f"Documentation query for PLUMED action '{action_name}' is under development.",
        "note": "This will be implemented using context7 integration to fetch real PLUMED documentation."
    }

async def best_practices_resource(scenario: str | None = None) -> dict:
    """
    Provides PLUMED best practices for specific scenarios.
    URI format: plumed://best_practices/{scenario}
    """
    if not scenario:
        return {
            "status": "error",
            "message": "Need to specify scenario to query best practices. Example: plumed://best_practices/protein_folding",
            "available_scenarios_info": "Future versions will provide available scenario lists or suggestions through context7."
        }

    # TODO: Query best practices through context7 (if context7 supports such queries)
    # Or maintain a local best practices knowledge base
    return {
        "scenario": scenario,
        "status": "pending_implementation",
        "message": f"PLUMED best practices query for scenario '{scenario}' is under development.",
        "example_usage_note": "Once implemented, you can access like this: access_mcp_resource server_name='plumed_mcp_server' uri='plumed://best_practices/metadynamics_setup'"
    }

# Note: These resource functions are not yet registered to the MCP server instance.
# This will be done in main.py or a dedicated resource registration module.