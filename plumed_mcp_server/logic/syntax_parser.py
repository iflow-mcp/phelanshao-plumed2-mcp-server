# This file contains preliminary syntax parsing logic for PLUMED input files

# A very basic list of known PLUMED actions (needs extensive expansion)
# This list can be obtained from PLUMED documentation or through context7 queries for more complete content
KNOWN_PLUMED_ACTIONS = {
    # CVs
    "DISTANCE", "ANGLE", "TORSION", "DIHEDRAL", "POLYMER_ANGLES", "POSITION", "CENTROID",
    "COORDINATION", "COORDINATIONNUMBER", "DHENERGY", "DSSP", "GYRATION", "RADIUSOFGYRATION",
    "RMSD", "CONTACTMAP", "ALPHARMSD", "ANTIBETARMSD", "PARABETARMSD", "HBONDS",
    "PROPERTYMAP", "PCAVARS", "MINDIST", "CELL", "VOLUME", "DENSITY", "FUNCSUM",
    "FUNCPROD", "FUNCMAP", "CUSTOM", "EXTERNAL", "SCRIPT", "COMBINE", "STATS",
    "LOCAL_AVERAGE", "ENSEMBLE_AVERAGE", "S2", "COMMITTOR", "PATHMSD", "PATHCOLVAR",
    "SPRING", "PIXEL", "GHOST", "TEMPLATE", "CAVITY_VOLUME", "SORPASS", "CRYSTAL_VECTOR",
    "CRYSTAL_PLANES", "CRYSTAL_MOMENTS", "CRYSTAL_CONTACTS", "CRYSTAL_GRAPH",
    "CLUSTER_PROPERTIES", "CLUSTER_DISTRIBUTION", "CLUSTER_ANALYSIS",

    # Biasing methods
    "METAD", "ABMD", "RESTRAINT", "MOVINGRESTRAINT", "WALLS", "UPPER_WALLS", "LOWER_WALLS",
    "VES", "OPES", "PBMETAD", "MAXENT", "HISTOGRAM", "HISTOGRAM_ANALYSIS", "TD", "EABF", "FUNCRES", # Added HISTOGRAM
    "LWALLS", "UWALLS", "MULTICOLVAR_BIAS",

    # Other actions
    "PRINT", "MOLINFO", "GROUP", "WHOLEMOLECULES", "FIT_TO_TEMPLATE", "DUMPATOMS", "FES_FROM_HISTOGRAM", # Added FES_FROM_HISTOGRAM
    "DUMPDERIVATIVES", "DUMPMASSES", "RESTART", "INCLUDE", "UNITS", "SET", "CLEAR",
    "UPDATE_IF", "END", "FLUSH", "NOP", "ASSERT", "FIX", "COMM", "READ", "WRITE",
    "DUMPFORCES", "DUMPMASSCHARGE", "DUMPGRAPH", "DUMPHISTOGRAM", "DUMPMULTICOLVAR",
    "DUMPREPLICAS", "DUMPTRACE", "DUMPPROPERTIES", "DUMPGRID", "DUMPPCAGRID",
    "DUMPPATHS", "DUMPFES", "DUMPTRAJECTORY", "DUMPREWEIGHTING", "DUMPENSEMBLE",
    "DUMPCLUSTER", "DUMPCLUSTERING", "DUMPCLUSTERS", "DUMPCLUSTERDISTRIBUTION",
    "DUMPCLUSTERANALYSIS", "DUMPCLUSTERPROPERTIES", "DUMPCLUSTERGRAPH",
    "DUMPCLUSTERCONTACTS", "DUMPCLUSTERMOMENTS", "DUMPCLUSTERPLANES", "DUMPCLUSTERVECTOR",
    "DUMPCLUSTERCAVITY", "DUMPCLUSTERSORPASS", "DUMPCLUSTERPIXEL", "DUMPCLUSTERGHOST",
    "DUMPCLUSTERTEMPLATE", "DUMPCLUSTERSPRING", "DUMPCLUSTERPATHMSD", "DUMPCLUSTERPATHCOLVAR",
    "DUMPCLUSTERCOMMITTOR", "DUMPCLUSTERS2", "DUMPCLUSTERLOCAL_AVERAGE", "DUMPCLUSTERENSEMBLE_AVERAGE",
    "DUMPCLUSTERSTATS", "DUMPCLUSTERCOMBINE", "DUMPCLUSTERSCRIPT", "DUMPCLUSTEREXTERNAL",
    "DUMPCLUSTERCUSTOM", "DUMPCLUSTERFUNCMAP", "DUMPCLUSTERFUNCPROD", "DUMPCLUSTERFUNCSUM",
    "DUMPCLUSTERDENSITY", "DUMPCLUSTERVOLUME", "DUMPCLUSTERCELL", "DUMPCLUSTERMINDIST",
    "DUMPCLUSTERPCAVARS", "DUMPCLUSTERPROPERTYMAP", "DUMPCLUSTERHBONDS", "DUMPCLUSTERANTIBETARMSD",
    "DUMPCLUSTERALPHARMSD", "DUMPCLUSTERCONTACTMAP", "DUMPCLUSTERRMSD", "DUMPCLUSTERGYRATION",
    "DUMPCLUSTERDSSP", "DUMPCLUSTERDHENERGY", "DUMPCLUSTERCOORDINATIONNUMBER", "DUMPCLUSTERCOORDINATION",
    "DUMPCLUSTERPOSITION", "DUMPCLUSTERPOLYMER_ANGLES", "DUMPCLUSTERTORSION", "DUMPCLUSTERANGLE",
    "DUMPCLUSTERDISTANCE", "INPUT", "OUTPUT", "REWEIGHT_BIAS", "REWEIGHT_TEMP", "REWEIGHT_KERNEL",
    "REWEIGHT_METAD", "REWEIGHT_OPES", "REWEIGHT_VES", "REWEIGHT_ABMD", "REWEIGHT_PBMETAD",
    "REWEIGHT_MAXENT", "REWEIGHT_HISTOGRAM_ANALYSIS", "REWEIGHT_TD", "REWEIGHT_EABF", "REWEIGHT_FUNCRES",
    "REWEIGHT_LWALLS", "REWEIGHT_UWALLS", "REWEIGHT_MULTICOLVAR_BIAS", "REWEIGHT_RESTRAINT",
    "REWEIGHT_MOVINGRESTRAINT", "REWEIGHT_WALLS", "REWEIGHT_UPPER_WALLS", "REWEIGHT_LOWER_WALLS",
    "REWEIGHT_SPRING", "REWEIGHT_PIXEL", "REWEIGHT_GHOST", "REWEIGHT_TEMPLATE", "REWEIGHT_CAVITY_VOLUME",
    "REWEIGHT_SORPASS", "REWEIGHT_CRYSTAL_VECTOR", "REWEIGHT_CRYSTAL_PLANES", "REWEIGHT_CRYSTAL_MOMENTS",
    "REWEIGHT_CRYSTAL_CONTACTS", "REWEIGHT_CRYSTAL_GRAPH", "REWEIGHT_CLUSTER_PROPERTIES",
    "REWEIGHT_CLUSTER_DISTRIBUTION", "REWEIGHT_CLUSTER_ANALYSIS", "REWEIGHT_CLUSTER_CONTACTS",
    "REWEIGHT_CLUSTER_MOMENTS", "REWEIGHT_CLUSTER_PLANES", "REWEIGHT_CLUSTER_VECTOR",
    "REWEIGHT_CLUSTER_CAVITY", "REWEIGHT_CLUSTER_SORPASS", "REWEIGHT_CLUSTER_PIXEL",
    "REWEIGHT_CLUSTER_GHOST", "REWEIGHT_CLUSTER_TEMPLATE", "REWEIGHT_CLUSTER_SPRING",
    "REWEIGHT_CLUSTER_PATHMSD", "REWEIGHT_CLUSTER_PATHCOLVAR", "REWEIGHT_CLUSTER_COMMITTOR",
    "REWEIGHT_CLUSTER_S2", "REWEIGHT_CLUSTER_LOCAL_AVERAGE", "REWEIGHT_CLUSTER_ENSEMBLE_AVERAGE",
    "REWEIGHT_CLUSTER_STATS", "REWEIGHT_CLUSTER_COMBINE", "REWEIGHT_CLUSTER_SCRIPT",
    "REWEIGHT_CLUSTER_EXTERNAL", "REWEIGHT_CLUSTER_CUSTOM", "REWEIGHT_CLUSTER_FUNCMAP",
    "REWEIGHT_CLUSTER_FUNCPROD", "REWEIGHT_CLUSTER_FUNCSUM", "REWEIGHT_CLUSTER_DENSITY",
    "REWEIGHT_CLUSTER_VOLUME", "REWEIGHT_CLUSTER_CELL", "REWEIGHT_CLUSTER_MINDIST",
    "REWEIGHT_CLUSTER_PCAVARS", "REWEIGHT_CLUSTER_PROPERTYMAP", "REWEIGHT_CLUSTER_HBONDS",
    "REWEIGHT_CLUSTER_ANTIBETARMSD", "REWEIGHT_CLUSTER_ALPHARMSD", "REWEIGHT_CLUSTER_CONTACTMAP",
    "REWEIGHT_CLUSTER_RMSD", "REWEIGHT_CLUSTER_GYRATION", "REWEIGHT_CLUSTER_DSSP",
    "REWEIGHT_CLUSTER_DHENERGY", "REWEIGHT_CLUSTER_COORDINATIONNUMBER", "REWEIGHT_CLUSTER_COORDINATION",
    "REWEIGHT_CLUSTER_POSITION", "REWEIGHT_CLUSTER_POLYMER_ANGLES", "REWEIGHT_CLUSTER_TORSION",
    "REWEIGHT_CLUSTER_ANGLE", "REWEIGHT_CLUSTER_DISTANCE",
    # ... (this list can be very long and ideally sourced from documentation)
}

# PLUMED special variables that can appear in ARG lists
KNOWN_SPECIAL_VARIABLES = {"time"}


def parse_parameters(param_string: str) -> dict:
    """
    Parses a PLUMED parameter string (e.g., "ATOMS=1,2 KAPPA=10.0 FILE=colvar.dat")
    into a dictionary. Handles values that might contain spaces if quoted,
    though PLUMED typically doesn't use quoted values extensively in its main syntax.
    This parser is simplified and assumes unquoted values for keys and values.
    It splits by space first, then by '='.
    """
    parameters = {}
    if not param_string.strip():
        return parameters

    # A more robust way to split, trying to respect potential values with spaces if they were quoted
    # For PLUMED, direct space splitting for KEY=VALUE pairs is usually fine.
    # We need to be careful not to split inside a value like FILE="my file.pdb"
    # However, PLUMED's own parser is quite specific.
    # Let's assume simple space separation for now and then split by '='.
    
    # This regex tries to find KEY=VALUE pairs, where VALUE can be a single token
    # or a comma-separated list of tokens. It's a simplification.
    # It doesn't handle quoted strings with spaces well.
    import re
    # Pattern to match KEY=VALUE pairs. VALUE can be a single word or comma-separated words.
    # It won't correctly handle values with spaces unless they are the last parameter.
    # Example: ATOMS=1,2,3 TEMP=300 FILE=my_file.dat
    # More complex example: ATOMS=@res1,@res2 LABEL=mycv PARAM="some value" -> PARAM will be tricky
    
    # Simpler approach: split by space, then for each part, split by '='
    # This won't work if values have spaces. PLUMED usually doesn't have spaces in values unless it's a filename.
    # For filenames, it's typically the last argument or handled by context.

    current_key = None
    accumulated_value = []
    
    # Split by space, but try to rejoin parts that are not new KEY= assignments
    # This is still tricky. A proper parser would be more stateful or use regex more carefully.
    # For now, a simpler split and join strategy:
    
    # Let's try a regex that splits by space NOT preceded by a comma or equals, and NOT followed by equals.
    # This is getting complicated. Let's use a simpler approach first.
    
    # Simplest: iterate through KEY=VALUE pairs by splitting.
    # This assumes KEY=VALUE pairs are space-separated.
    
    # A common way PLUMED parameters are structured:
    # LABEL: ACTION KEY1=VAL1 KEY2=VAL2,VAL3 KEY3=VAL4
    # We need to parse "KEY1=VAL1 KEY2=VAL2,VAL3 KEY3=VAL4"
    
    # Split by space to get potential "KEY=VALUE" tokens
    raw_parts = param_string.split()
    
    i = 0
    while i < len(raw_parts):
        part = raw_parts[i]
        if "=" in part:
            key_val_split = part.split("=", 1)
            key = key_val_split[0].upper() # PLUMED keywords are case-insensitive but usually uppercase
            
            if len(key_val_split) > 1:
                value = key_val_split[1]
                # Check if the next part is a continuation of the value (e.g. for file paths with spaces, though rare)
                # This is a very simplified heuristic and might not cover all PLUMED cases.
                # PLUMED usually doesn't have unquoted spaces in values.
                # If a value is like "REFERENCE=file with spaces.pdb", this simple split won't work.
                # For now, assume values don't have unquoted spaces.
                parameters[key] = value
            else: # Key without value, e.g. NOPBC
                parameters[key] = "" # Or True, depending on how PLUMED treats valueless keywords
            i += 1
        else:
            # This part is not a KEY=VALUE, it might be a standalone keyword (like NOPBC if not KEY=)
            # or part of a previous value if we were to support quoted spaces.
            # For now, if it's not KEY=VALUE, we might ignore it or log a warning.
            # Or, it could be a flag like "NOPBC"
            # Let's assume such flags are also keys, possibly with an implicit true value or empty string.
            # For robustness, we should probably have a list of known flags.
            # If it's a known flag, add it. Otherwise, it might be an error or unparsed.
            # For now, let's assume valueless keywords are like `KEY=`
            # This part is tricky without full PLUMED grammar.
            # Let's assume for now that if it doesn't contain '=', it's a standalone flag.
            # parameters[part.upper()] = True # Represent as boolean flag
            # This is too presumptive. Let's stick to KEY=VALUE for now.
            # If a part doesn't have '=', it could be an error or a multi-word value from a previous key.
            # This simple parser will break on multi-word values.
            # print(f"Warning: Unparsed parameter part '{part}' in '{param_string}'")
            i += 1 # Move to next part
            
    return parameters


def parse_plumed_line(line_number: int, line_content: str) -> dict:
    """
    Parse a single line of PLUMED input.
    Extract action name, label and parameter dictionary.
    """
    stripped_line = line_content.strip()
    if not stripped_line or stripped_line.startswith("#"):
        return {"type": "comment_or_empty", "original_line": line_content, "line_number": line_number}

    # Check if line contains a colon to determine if it has a label
    if ":" in stripped_line:
        # Split on the first colon to separate label:action from parameters
        colon_split = stripped_line.split(":", 1)
        label_action_part = colon_split[0].strip()
        rest_of_line = colon_split[1].strip()
        
        # Now split the rest to get action and parameters
        rest_parts = rest_of_line.split(None, 1)
        action = rest_parts[0].strip().upper() if rest_parts else ""
        parameters_str = rest_parts[1] if len(rest_parts) > 1 else ""
        
        label = label_action_part
        action_label_parts = [label, action]
    else:
        # No colon, so no label, just action and parameters
        parts = stripped_line.split(None, 1)
        action = parts[0].strip().upper()
        parameters_str = parts[1] if len(parts) > 1 else ""
        label = None
        action_label_parts = [action]
    
    # action and label are already set above
    parameters = {}

    if not action: # If action part was empty after stripping, e.g. "mylabel:"
        # This could be a label definition line if PLUMED supports it, or an error.
        # For now, assume action is required.
        # However, PLUMED allows "mylabel: DISTANCE ..."
        # If action_label_parts[1] was empty, then action would be empty.
        # This case needs to be handled: if label is present, action must also be present.
        if label and len(action_label_parts) == 2 and not action_label_parts[1].strip(): # e.g. "mylabel:"
             return {"type": "error", "error": f"Action missing after label '{label}' definition.", "original_line": line_content, "line_number": line_number}

    parameters = parse_parameters(parameters_str)
    
    return {
        "type": "action",
        "action": action,
        "label": label, # Can be None
        "parameters": parameters,
        "original_line": line_content,
        "line_number": line_number
    }

def validate_plumed_input_preliminary(plumed_input: str, nreplicas: int | None = None) -> dict: # Will rename or enhance
    """
    Enhanced syntax validation for PLUMED input content.
    Check items:
    1. Keyword spelling correctness (action names).
    2. Basic parameter parsing.
    3. Preliminary ARG and @group reference checks.
    4. @replicas value count matching with provided nreplicas.
    """
    errors = []
    warnings = []
    parsed_lines_data = [] # Store full parsed data for each line
    defined_labels = set() # Store all labels defined so far (CVs, biases, etc.)
    defined_groups = set() # Store labels of defined GROUPs specifically

    lines = plumed_input.splitlines()
    for i, line_content in enumerate(lines):
        line_number = i + 1
        parsed_line = parse_plumed_line(line_number, line_content)
        parsed_lines_data.append(parsed_line)

        if parsed_line["type"] == "action":
            action_name = parsed_line["action"]
            label = parsed_line["label"]
            parameters = parsed_line["parameters"]

            if label:
                if label in defined_labels:
                    errors.append(f"Line {line_number}: Label '{label}' is defined multiple times. Original line: '{parsed_line['original_line']}'")
                else:
                    defined_labels.add(label)
                    if action_name == "GROUP":
                        defined_groups.add(label)
            
            if not action_name: # Should be caught by parse_plumed_line if label exists but action is empty
                 errors.append(f"Line {line_number}: Action name is empty. Original line: '{parsed_line['original_line']}'")
                 continue


            if action_name not in KNOWN_PLUMED_ACTIONS:
                # Heuristic: if it's not all uppercase, it might be a typo or an undeclared custom function/var
                # PLUMED actions are case-insensitive but conventionally uppercase. Our KNOWN_PLUMED_ACTIONS is uppercase.
                # If action_name itself is a defined label (e.g. from a SCRIPT), this check is too simple.
                # For now, stick to known actions.
                errors.append(
                    f"Line {line_number}: Unknown or unsupported PLUMED action '{action_name}'. "
                    f"Original line: '{parsed_line['original_line']}'"
                )
            
            # Check for references in parameters (ARG, ATOMS, etc.)
            # First, collect all @replicas warnings to ensure they appear first
            replicas_warnings = []
            other_warnings = []
            
            for param_key, param_value_str in parameters.items():
                # Check for @group references in any parameter value
                # This is a simplification; only certain parameters like ATOMS or specific ARG for some CVs accept @group.
                # A more robust check would be action-specific.
                
                # Split value by comma to handle lists like ATOMS=@g1,@g2,1-10 or ARG=cv1,@g1
                # However, for @replicas, the comma is part of its own syntax.
                
                if param_value_str.startswith("@replicas:"):
                    if nreplicas is not None:
                        try:
                            replica_values_str = param_value_str.split(":", 1)[1]
                            num_replica_values = len(replica_values_str.split(','))
                            if num_replica_values != nreplicas:
                                replicas_warnings.append(
                                    f"Line {line_number}: Number of @replicas values ({num_replica_values}) in parameter {param_key} "
                                    f"does not match provided replica count ({nreplicas}). "
                                    f"Original line: '{parsed_line['original_line']}'"
                                )
                        except IndexError:
                             errors.append(
                                f"Line {line_number}: Invalid @replicas format in parameter {param_key}: '{param_value_str}'. "
                                f"Original line: '{parsed_line['original_line']}'"
                            )
                    else:
                        replicas_warnings.append(
                            f"Line {line_number}: Parameter {param_key} uses @replicas syntax, but total replica count (nreplicas) not provided for validation. "
                            f"Original line: '{parsed_line['original_line']}'"
                        )
                else: # Handle non-@replicas parameter values for @group and ARG checks
                    potential_refs = param_value_str.split(',')
                    for ref_candidate in potential_refs:
                        ref_candidate_stripped = ref_candidate.strip()
                        if ref_candidate_stripped.startswith("@"):
                            group_name = ref_candidate_stripped[1:]
                            if group_name not in defined_groups:
                                other_warnings.append(
                                    f"Line {line_number}: Group '@{group_name}' referenced in parameter {param_key} may be undefined or not defined before its use. "
                                    f"Original line: '{parsed_line['original_line']}'"
                                )
                        # ARG specific check (for CVs, not atom numbers)
                        elif param_key == "ARG":
                            base_label = ref_candidate_stripped.split('.')[0]
                            if base_label and base_label not in defined_labels and base_label not in KNOWN_SPECIAL_VARIABLES:
                                if base_label.replace('_','').isalnum() and not base_label.isdigit():  # Basic check for typical label format
                                    other_warnings.append(
                                        f"Line {line_number}: Label '{base_label}' in ARG parameter may be undefined or not defined before its use. "
                                        f"Original line: '{parsed_line['original_line']}'"
                                    )
            
            # Add replicas warnings first, then other warnings
            warnings.extend(replicas_warnings)
            warnings.extend(other_warnings)
            
            # TODO: Add more specific parameter checks for common actions based on action_name
            # e.g., METAD requires SIGMA, HEIGHT, PACE
            # e.g., PRINT requires FILE, STRIDE (or defaults)
            # This would require a schema for each PLUMED action.

        elif parsed_line["type"] == "error":
            errors.append(f"Line {line_number}: Parse error - {parsed_line['error']}. Original line: '{parsed_line['original_line']}'")

    # Count only action lines for parsed_lines_count
    action_lines_count = len([line for line in parsed_lines_data if line["type"] == "action"])
    return {"errors": errors, "warnings": warnings, "parsed_lines": parsed_lines_data, "parsed_lines_count": action_lines_count}