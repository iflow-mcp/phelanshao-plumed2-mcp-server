# This file contains logic for generating PLUMED bias method definitions

def generate_bias_method_definition(bias_config: dict, cv_labels: list[str]) -> str:
    """
    Generate a single bias method PLUMED definition line based on given configuration.

    Args:
        bias_config: Dictionary containing bias type and parameters.
                     Example:
                     {
                         "type": "METAD",
                         "parameters": {
                             "PACE": 500,
                             "HEIGHT": 1.2,
                             "SIGMA": "0.1,0.05", # can be string or number list
                             "BIASFACTOR": 10,
                             "TEMP": 300,
                             "GRID_MIN": "-pi,-pi", # example parameter
                             "GRID_MAX": "pi,pi"    # example parameter
                         }
                     }
                     Note: ARG parameter is usually inferred automatically from cv_labels.
                           If user provides ARG in parameters, user's version takes priority.
        cv_labels:   List of collective variable labels defined before this bias method.
                     Used to auto-populate ARG parameter (if not provided in bias_config["parameters"]).

    Returns:
        PLUMED bias method definition string.
    """
    bias_type = bias_config.get("type", "").upper()
    parameters = bias_config.get("parameters", {})
    
    # Bias methods usually need a label, e.g. "metad:" or "restraint-wall:"
    # We use lowercase type as default label prefix, user can provide "LABEL" in parameters to override
    bias_label = parameters.pop("LABEL", bias_type.lower()) # Remove LABEL from parameters since it goes at line start

    if not bias_type:
        return f"# Error: Bias type not specified in configuration: {bias_config}\n"
    if not bias_label:
        return f"# Error: Bias label cannot be generated: {bias_config}\n"

    output_parts = [f"{bias_label}: {bias_type}"]

    # Handle ARG parameter first
    # If user explicitly provides ARG in parameters, use it
    # Otherwise, if cv_labels is not empty, use all defined CVs
    if "ARG" in parameters:
        output_parts.append(f"ARG={parameters['ARG']}")
    elif cv_labels:
        output_parts.append(f"ARG={','.join(cv_labels)}")
    elif bias_type not in ["WALLS"]:  # WALLS may not need ARG
        return f"# Warning: Bias method '{bias_label}' may need ARG parameter, but no CV labels provided and user did not specify ARG.\n"
    
    # Add other parameters (excluding ARG since it's already handled)
    for param_key, param_value in parameters.items():
        if param_key.upper() == "ARG":  # Skip ARG since we handled it above
            continue
        # SIGMA, GRID_MIN, GRID_MAX etc. may contain comma-separated values
        # PLUMED usually accepts these as single strings
        if isinstance(param_value, list):  # e.g. SIGMA=[0.1, 0.05]
            param_value_str = ",".join(map(str, param_value))
        else:
            param_value_str = str(param_value)
        output_parts.append(f"{param_key.upper()}={param_value_str}")

    return " ".join(output_parts) + "\n"

def generate_bias_section(bias_config: dict | None, cv_definitions: list[dict]) -> str:
    """
    Generate complete bias method section.
    
    Args:
        bias_config: Configuration for single bias method, or None.
        cv_definitions: List of previously defined CV configurations, used to extract labels for populating ARG.
    """
    if not bias_config:
        return "# No bias method configuration provided.\n"

    # Extract labels from CV definitions
    cv_labels = [cv.get("label", cv.get("type","unknown_cv").lower()) for cv in cv_definitions if cv.get("type") != "MOLINFO"]
    
    output = "# Bias Method Definition\n"
    output += generate_bias_method_definition(bias_config, cv_labels)
    output += "\n" # Add an empty line after bias method definition block
    return output

# Example usage (for testing)
if __name__ == '__main__':
    example_cvs = [
        {"type": "DISTANCE", "atoms": [1, 10], "label": "dist1"},
        {"type": "TORSION", "atoms": [1, 2, 3, 4], "label": "phi"}
    ]

    metad_config = {
        "type": "METAD",
        "parameters": {
            "PACE": 100,
            "HEIGHT": 2.5,
            "SIGMA": [0.2, 0.35], # Test list form of sigma
            "BIASFACTOR": 8,
            "TEMP": 300,
            "LABEL": "meta" # Custom label
        }
    }
    print(generate_bias_section(metad_config, example_cvs))

    restraint_config = {
        "type": "RESTRAINT",
        "parameters": {
            "ARG": "dist1", # User explicitly provides ARG
            "KAPPA": 500,
            "AT": 0.5
        }
    }
    print(generate_bias_section(restraint_config, example_cvs))
    
    wall_config = {
        "type": "WALLS",
        "parameters": {
            # WALLS may have its own parameter structure, e.g. multiple ARG_MIN, ARG_MAX, KAPPA_MIN, KAPPA_MAX
            # Simplified handling here, assuming parameters are provided directly
            "ARG": "dist1", # Assume wall acts on dist1
            "LOWER_WALLS": "0.2",
            "UPPER_WALLS": "0.8",
            "KAPPAS": "1000,1000",
            "EXPONENTS": "2,2",
            "OFFSETS": "0,0"
        }
    }
    print(generate_bias_section(wall_config, example_cvs))

    # Test case without CV (should have warning or error, unless user provides ARG)
    metad_no_cv_arg_provided = {
        "type": "METAD",
        "parameters": {
            "ARG": "external_cv1,external_cv2", # User provides their own
            "PACE": 100, "HEIGHT": 1.0, "SIGMA": "0.1,0.1"
        }
    }
    print(generate_bias_section(metad_no_cv_arg_provided, []))

    metad_no_cv_no_arg = {
        "type": "METAD",
        "parameters": {
             "PACE": 100, "HEIGHT": 1.0, "SIGMA": "0.1,0.1"
        }
    }
    print(generate_bias_section(metad_no_cv_no_arg, []))