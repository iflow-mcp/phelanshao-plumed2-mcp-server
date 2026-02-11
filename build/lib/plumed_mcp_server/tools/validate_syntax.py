from typing import Optional, Dict, Any
from ..logic.syntax_parser import validate_plumed_input_preliminary

async def validate_plumed_syntax(
    plumed_input: str,
    check_performance: Optional[bool] = False,
    number_of_replicas: Optional[int] = None  # New parameter
) -> Dict[str, Any]:
    """
    Validate PLUMED input file syntax correctness.

    Args:
        plumed_input: PLUMED input file content (string format).
        check_performance: Whether to perform performance check (optional, not used in preliminary implementation).
        number_of_replicas: Number of replicas in the system (optional, used to validate @replicas syntax).

    Returns:
        Dictionary containing validation results, including error and warning lists.
    """
    # Note: Logging removed since ctx is no longer available
    # Could add logging here if needed using standard logging module

    # Call enhanced validation logic
    validation_result = validate_plumed_input_preliminary(
        plumed_input=plumed_input,
        nreplicas=number_of_replicas  # Pass replica count
    )

    response = {
        "success": not bool(validation_result["errors"]),
        "errors": validation_result["errors"],  # List of detailed errors
        "warnings": validation_result["warnings"],
        "parsed_lines_count": validation_result.get("parsed_lines_count", len(validation_result["parsed_lines"])),
        "performance_check_requested": check_performance,
        "number_of_replicas_provided_for_validation": number_of_replicas,
        "notes": [],
        # Fields to be added for error response format
        "error": None,
        "suggestions": None
    }

    if not response["success"]:
        response["error"] = "Syntax errors found in PLUMED input."  # General error message
        if response["errors"]:
            response["error"] += f" First error: {response['errors'][0][:100]}..."  # Add snippet of first error
        response["suggestions"] = [
            "Please carefully check the detailed error information in the 'errors' list.",
            "Check the syntax of relevant directives against the PLUMED manual.",
            "Ensure all referenced labels (CVs, groups) are correctly defined."
        ]
        response["notes"].append("Syntax errors found. Please check the 'errors' list for detailed information.")
    
    if check_performance:
        response["notes"].append("Performance check functionality will be implemented in future versions.")
    
    if number_of_replicas is None:
        response["notes"].append("Number of replicas (number_of_replicas) not provided, validation involving @replicas syntax may be incomplete.")

    if not response["errors"] and not response["warnings"]:
        response["notes"].append("Preliminary syntax check passed, no obvious errors or warnings found.")
    elif not response["errors"] and response["warnings"]:
        response["notes"].append("Preliminary syntax check passed, but some warnings found. Please check the 'warnings' list.")


    return response

# Note: This tool is not yet registered to the MCP server instance.
# This will be completed in main.py or a dedicated tool registration module.