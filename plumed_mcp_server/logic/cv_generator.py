# This file contains logic for generating PLUMED collective variable (CV) definitions

def format_atom_list(atoms: list[int | str]) -> str:
    """Format atom list into PLUMED-acceptable string."""
    return ",".join(map(str, atoms))

def generate_cv_definition(cv_config: dict) -> str:
    """
    Generate a single collective variable PLUMED definition line based on given configuration.

    Args:
        cv_config: Dictionary containing CV type, atoms, label and parameters.
                   Example:
                   {
                       "type": "DISTANCE",
                       "atoms": [1, 2],
                       "label": "d1",
                       "parameters": {} # optional parameters
                   }
                   {
                       "type": "RMSD",
                       "atoms": ["@protein"], # can be atom group labels
                       "label": "rmsd_protein",
                       "parameters": {"REFERENCE": "ref.pdb", "TYPE": "OPTIMAL"}
                   }

    Returns:
        PLUMED CV definition string.
    """
    cv_type = cv_config.get("type", "").upper()
    atoms = cv_config.get("atoms", [])
    # Ensure labels are optional or meaningful for special types like GROUP and MOLINFO
    default_label = cv_type.lower() if cv_type not in ["MOLINFO"] else None
    label = cv_config.get("label", default_label)
    parameters = cv_config.get("parameters", {})

    if not cv_type:
        return f"# Error: CV/directive type not specified in configuration: {cv_config}\n"
    
    # MOLINFO usually has no label and is handled separately by generate_plumed_input
    if cv_type == "MOLINFO":
        param_str_parts = []
        for param_key, param_value in parameters.items():
            param_str_parts.append(f"{param_key.upper()}={param_value}")
        # MOLINFO usually has no label, e.g. "MOLINFO STRUCTURE=file.pdb"
        # If user provides a label, we can include it, but this is not standard
        base_cmd = f"MOLINFO {' '.join(param_str_parts)}"
        if label:
             return f"# Warning: MOLINFO directive ('{label}') usually does not use labels. Generated: {base_cmd}\n" + base_cmd + "\n"
        return base_cmd + "\n"

    if not label and cv_type not in ["MOLINFO"]: # MOLINFO already handled, other types need labels
        return f"# Error: Label for CV/directive '{cv_type}' not specified in configuration or cannot be generated from type: {cv_config}\n"

    output_parts = [f"{label}: {cv_type}"]

    # GROUP directive mainly uses ATOMS
    if cv_type == "GROUP":
        if not atoms:
            return f"# Error: GROUP '{label}' definition missing ATOMS parameter.\n"
        atom_str = format_atom_list(atoms)
        output_parts.append(f"ATOMS={atom_str}")
        # GROUP usually has no other parameters, but if user provides them, add them too, though they may be invalid
        for param_key, param_value in parameters.items():
            # Note: warnings list is not defined in this scope, so we'll include warning in output
            output_parts.append(f"# Warning: GROUP '{label}' may not support parameter '{param_key}'")
            output_parts.append(f"{param_key.upper()}={param_value}")

    elif atoms: # For other CVs that need ATOMS
        atom_str = format_atom_list(atoms)
        output_parts.append(f"ATOMS={atom_str}")

    # Add other parameters (for non-GROUP types)
    if cv_type != "GROUP":
        for param_key, param_value in parameters.items():
            output_parts.append(f"{param_key.upper()}={param_value}")
    
    # Special handling for CUSTOM CV
    if cv_type == "CUSTOM":
        if not parameters.get("ARG") or not parameters.get("FUNC"):
             # The returned string already contains label and cv_type
             return f"# Warning: CUSTOM CV '{label}' may be missing ARG or FUNC parameters.\n" + " ".join(output_parts) + "\n"
       # CUSTOM CV's ATOMS keyword is usually not used directly, unless its FUNC references original atoms.
       # If 'atoms' field is used for CUSTOM CV, it will be added to output_parts.
       # No need to remove it here, assuming user knows what they're doing.

    return " ".join(output_parts) + "\n"

def generate_all_cvs(cv_list: list[dict]) -> str:
    """
    Generate PLUMED definitions for all CV configurations in the list.
    """
    if not cv_list:
        return "# No collective variable definitions provided.\n"
    
    output = "# Collective Variables and Group Definitions\n" # Updated title
    processed_cv_configs = []

    # Process all GROUP definitions first, as they may be referenced by other CVs
    group_definitions_str = ""
    other_definitions_str = ""

    for cv_config in cv_list:
        cv_type = cv_config.get("type", "").upper()
        if cv_type == "GROUP":
            group_definitions_str += generate_cv_definition(cv_config)
        elif cv_type == "MOLINFO":
            # MOLINFO is usually handled by main generator, but if encountered here, generate it too
            # However, this may cause duplication if main generator also adds MOLINFO
            output += f"# Note: MOLINFO directive '{cv_config.get('label', '')}' encountered in CV list.\n"
            output += generate_cv_definition(cv_config)
        else:
            other_definitions_str += generate_cv_definition(cv_config)
            
    output += group_definitions_str
    if group_definitions_str and other_definitions_str: # If both exist, add a newline
        output += "\n"
    output += other_definitions_str
    
    # If final output only has title, it means no valid CV or GROUP was processed
    if output.strip() == "# Collective Variables and Group Definitions":
        return "# No valid collective variable or group definitions provided.\n"
        
    output += "\n" # Add an empty line after CV definition block
    return output

# Example usage (for testing)
if __name__ == '__main__':
    cvs_example = [
        {"type": "GROUP", "atoms": ["1-10"], "label": "g1"},
        {"type": "DISTANCE", "atoms": ["@g1", 100], "label": "dist1"}, # Use defined group
        {"type": "TORSION", "atoms": [1, 2, 3, 4], "label": "phi"},
        {"type": "GYRATION", "atoms": ["@alpha_carbons"], "label": "rg_ca"},
        {
            "type": "RMSD",
            "atoms": ["1-100"],
            "label": "rmsd_backbone",
            "parameters": {"REFERENCE": "initial.pdb", "TYPE": "OPTIMAL"}
        },
        {
            "type": "CUSTOM",
            "label": "custom_cv",
            "parameters": {
                "ARG": "dist1,phi",
                "FUNC": "x*y",
                "PERIODIC": "NO"
            }
        },
        {"type": "MOLINFO", "parameters": {"STRUCTURE": "my.pdb"}} # MOLINFO without label
    ]
    print(generate_all_cvs(cvs_example))

    # Test case without label (should error for non-MOLINFO/GROUP)
    cv_no_label = [{"type": "DISTANCE", "atoms": [5,6]}]
    print(generate_all_cvs(cv_no_label))
    
    # Test case without atoms (e.g. some CUSTOM CV, or erroneous GROUP)
    cv_no_atoms_custom = [{"type": "CUSTOM", "label": "c1", "parameters": {"ARG":"var1", "FUNC":"var1^2", "PERIODIC":"NO"}}]
    print(generate_all_cvs(cv_no_atoms_custom))
    
    cv_no_atoms_group = [{"type": "GROUP", "label": "g_empty"}]
    print(generate_all_cvs(cv_no_atoms_group))

    # Test only MOLINFO
    only_molinfo = [{"type": "MOLINFO", "parameters": {"STRUCTURE": "ref.pdb"}, "label":"ref_struct"}]
    print(generate_all_cvs(only_molinfo))