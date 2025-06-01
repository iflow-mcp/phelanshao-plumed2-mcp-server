from typing import List, Dict, Any, Optional

from ..logic.cv_generator import generate_all_cvs
from ..logic.bias_generator import generate_bias_section
from ..logic.output_generator import generate_output_section
# from ..logic.performance_optimizer import optimize_performance # Task 3.1
# from ..logic.syntax_parser import validate_plumed_input_preliminary # Optional: validate immediately after generation

async def generate_plumed_input(
    simulation_type: str,
    collective_variables: List[Dict[str, Any]],
    bias_method: Optional[Dict[str, Any]] = None,
    output_requirements: Optional[Dict[str, Any]] = None,
    system_info: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Generate PLUMED input file based on user requirements.
    """
    # Note: Logging removed since ctx is no longer available
    # Could add logging here if needed using standard logging module

    plumed_input_parts = []
    explanation = []
    warnings = []
    optimizations_applied = [] # Future use for recording optimizations

    # 1. Handle System Info (e.g. MOLINFO)
    if system_info and system_info.get("pdb_file"):
        pdb_file = system_info["pdb_file"]
        plumed_input_parts.append(f"MOLINFO STRUCTURE={pdb_file} # (from system_info.pdb_file)\n")
        explanation.append(f"Included MOLINFO STRUCTURE={pdb_file} based on provided system information.")
    elif system_info and not system_info.get("pdb_file"):
        explanation.append("System information provided, but no PDB file specified for MOLINFO.")
    else:
        explanation.append("No system information (e.g., PDB for MOLINFO) provided.")


    # 2. Generate collective variable definitions
    if not collective_variables:
        return {
            "success": False,
            "error": "Collective variables (collective_variables) are required but not provided.",
            "plumed_input": None,
            "explanation": ["Failed: Collective variables are mandatory."],
            "warnings": warnings,
            "optimizations": optimizations_applied
        }
    
    cv_section = generate_all_cvs(collective_variables)
    plumed_input_parts.append(cv_section)
    explanation.append(f"Generated {len(collective_variables)} collective variable definition(s).")
    if "# Error:" in cv_section or "# Warning:" in cv_section:
        warnings.append("Issues found during CV generation. Please check the PLUMED input.")

    # 3. Generate bias method
    if bias_method:
        bias_section_str = generate_bias_section(bias_method, collective_variables)
        plumed_input_parts.append(bias_section_str)
        explanation.append(f"Generated bias method section for type: {bias_method.get('type','N/A')}.")
        if "# Error:" in bias_section_str or "# Warning:" in bias_section_str:
            warnings.append("Issues found during bias method generation. Please check the PLUMED input.")
    else:
        explanation.append("No bias method requested.")

    # 4. Generate output configuration
    if output_requirements:
        output_section_str = generate_output_section(output_requirements, collective_variables, bias_method)
        plumed_input_parts.append(output_section_str)
        explanation.append("Generated PRINT statement based on output requirements.")
        if "# Error:" in output_section_str or "# Warning:" in output_section_str:
            warnings.append("Issues found during PRINT statement generation. Please check the PLUMED input.")
    else:
        explanation.append("No specific output requirements provided; default PRINT statement might be omitted or basic.")
        # Consider adding a default PRINT if no output_requirements are given but CVs exist.
        # For now, if not specified, no PRINT is added by output_generator.

    # 5. Performance optimization (placeholder - Task 3.1)
    # final_plumed_input = "".join(plumed_input_parts)
    # if system_info:
    #     optimized_input, applied_opts = optimize_performance(final_plumed_input, system_info)
    #     if applied_opts:
    #         final_plumed_input = optimized_input
    #         optimizations_applied.extend(applied_opts)
    #         explanation.append(f"Applied performance optimizations: {', '.join(applied_opts)}")
    # else:
    #     explanation.append("No system_info provided for potential performance optimizations.")
    final_plumed_input = "".join(plumed_input_parts)
    explanation.append("Performance optimization step is planned for a future update.")


    # 6. (Optional) Post-generation validation
    # validation_results = validate_plumed_input_preliminary(final_plumed_input)
    # if validation_results["errors"]:
    #     warnings.append("Post-generation syntax check found errors:")
    #     warnings.extend(validation_results["errors"])
    # if validation_results["warnings"]:
    #     warnings.append("Post-generation syntax check found warnings:")
    #     warnings.extend(validation_results["warnings"])
    explanation.append("Post-generation syntax validation is planned for a future update.")


    return {
        "success": True, # Assume basic success at this point, specific issues reflected in warnings or subsequent validation
        "plumed_input": final_plumed_input.strip(),
        "explanation": explanation,
        "warnings": warnings,
        "optimizations": optimizations_applied,
        "simulation_type_received": simulation_type # Echo received simulation type
    }

# Note: This tool is not yet registered to the MCP server instance.