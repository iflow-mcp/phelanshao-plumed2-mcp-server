# This file contains logic for generating PLUMED PRINT statements

def generate_print_statement(output_config: dict, available_variables: list[str]) -> str:
    """
    Generate PLUMED PRINT statement based on given configuration.

    Args:
        output_config: Dictionary containing output requirements.
                       Example:
                       {
                           "stride": 100,
                           "filename": "COLVAR",
                           "variables": ["dist1", "phi", "metad.bias"] # variable labels to output
                       }
        available_variables: List of variable labels defined before this PRINT statement that are available for output
                             (e.g. CV labels, bias component labels like 'metad.bias').
                             If output_config["variables"] is empty or not provided,
                             defaults to printing all available_variables.

    Returns:
        PLUMED PRINT statement string.
    """
    stride = output_config.get("stride", 1000) # default stride
    filename = output_config.get("filename", "COLVAR") # default filename
    variables_to_print = output_config.get("variables", [])

    if not variables_to_print and available_variables:
        variables_to_print = available_variables
    elif not variables_to_print and not available_variables:
        return f"# Warning: No variables specified for PRINT, and no available variables to auto-populate ARG.\n"
    elif not available_variables and variables_to_print:
        # User specified variables, but we don't have available variable list to validate them
        # In this case, we trust user input, but could add a warning
        pass # Allow user to specify variables that may be dynamically generated or unknown to us

    if not variables_to_print: # Check again, in case available_variables is also empty
         return f"# Error: PRINT statement missing ARG parameter, no variables to print.\n"

    arg_string = ",".join(variables_to_print)
    
    # Check if any variables contain dots, e.g. "metad.bias", which is legal in PLUMED
    # No special handling needed, PLUMED will parse correctly

    print_line = f"PRINT ARG={arg_string} FILE={filename} STRIDE={stride}\n"
    
    return print_line

def generate_output_section(
    output_req_config: dict | None,
    cv_definitions: list[dict],
    bias_config: dict | None
) -> str:
    """
    Generate complete output section (PRINT statements).
    
    Args:
        output_req_config: Output requirements configuration, or None.
        cv_definitions: List of previously defined CV configurations, used to extract labels.
        bias_config: Previously defined bias method configuration, used to extract possible bias component labels (like 'metad.bias').
    """
    if not output_req_config:
        return "# No output requirements configuration provided, will not generate PRINT statement.\n"

    available_vars = []
    # Extract labels from CV definitions
    for cv in cv_definitions:
        if cv.get("label"):
            available_vars.append(cv["label"])
        elif cv.get("type") and cv.get("type") != "MOLINFO": # If no label, use lowercase type as fallback
            available_vars.append(cv["type"].lower())
            
    # Extract possible output variables from bias configuration (e.g., bias component)
    if bias_config and bias_config.get("type"):
        bias_type_lower = bias_config["type"].lower()
        bias_label = bias_config.get("parameters", {}).get("LABEL", bias_type_lower)
        
        # Common bias output is <bias_label>.bias
        available_vars.append(f"{bias_label}.bias")
        
        # METAD may also have other outputs, like metad.rbias, metad.w, metad.count etc.
        # VES/OPES also have their specific outputs
        # In initial implementation, we only add .bias
        if bias_config["type"] == "METAD":
            # metad_hills_file = bias_config.get("parameters", {}).get("FILE", "HILLS") # HILLS file is a special output of METAD
            # available_vars.append(f"{bias_label}.hills") # This is usually not part of PRINT ARG
            pass


    output = "# Output Section\n"
    output += generate_print_statement(output_req_config, available_vars)
    return output

# Example usage (for testing)
if __name__ == '__main__':
    example_cvs_for_print = [
        {"type": "DISTANCE", "atoms": [1, 10], "label": "dist1"},
        {"type": "TORSION", "atoms": [1, 2, 3, 4], "label": "phi"}
    ]
    example_bias_for_print = {
        "type": "METAD",
        "parameters": {"LABEL": "myMeta", "PACE":100, "HEIGHT":1.0, "SIGMA":"0.1,0.1", "ARG":"dist1,phi"}
    }

    output_req1 = {
        "stride": 500,
        "filename": "output.dat",
        "variables": ["dist1", "phi", "myMeta.bias"]
    }
    print(generate_output_section(output_req1, example_cvs_for_print, example_bias_for_print))

    # Test auto-populating ARG
    output_req2 = {
        "stride": 200,
        "filename": "AUTO_COLVAR"
    }
    print(generate_output_section(output_req2, example_cvs_for_print, example_bias_for_print))
    
    # Test case without CV and Bias, but user specified variables
    output_req3 = {
        "variables": ["external_var1", "time"] # time is PLUMED built-in
    }
    print(generate_output_section(output_req3, [], None))

    # Test case with no variables at all
    output_req4 = {}
    print(generate_output_section(output_req4, [], None)) # Should have warning/error

    # Test only CV, no bias
    print(generate_output_section(output_req2, example_cvs_for_print, None))