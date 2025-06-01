# This file contains performance optimization suggestion logic for PLUMED input files

from ..logic.syntax_parser import parse_plumed_line  # For parsing input

# This is a very simplified threshold and suggestion list, needs adjustment based on actual experience and PLUMED documentation
DEFAULT_SUGGESTED_STRIDE_FOR_PRINT = 1000
DEFAULT_SUGGESTED_STRIDE_FOR_CV = 100  # For computationally intensive CVs
LARGE_SYSTEM_NATOMS_THRESHOLD = 10000
METAD_RECOMMENDED_MIN_PACE = 100  # Example value

def suggest_plumed_performance_optimizations(
    plumed_input: str,
    natoms: int | None = None,
    simulation_length_steps: int | None = None
) -> list[str]:
    """
    Analyze PLUMED input and provide performance optimization suggestions.
    Currently, this function only provides suggestions, does not modify input.

    Args:
        plumed_input: Complete content of PLUMED input file.
        natoms: Number of atoms in the system.
        simulation_length_steps: Total number of simulation steps.

    Returns:
        A list containing optimization suggestion strings.
    """
    suggestions = []
    lines = plumed_input.splitlines()
    parsed_actions = []

    for i, line_content in enumerate(lines):
        parsed = parse_plumed_line(line_number=i + 1, line_content=line_content)
        if parsed["type"] == "action":
            parsed_actions.append(parsed)

    # 1. Suggestions based on system size
    if natoms is not None:
        if natoms > LARGE_SYSTEM_NATOMS_THRESHOLD:
            suggestions.append(
                f"System atom count ({natoms}) is large (> {LARGE_SYSTEM_NATOMS_THRESHOLD}). "
                "Consider using NLIST keyword for optimization of computationally intensive CVs (like COORDINATION, RMSD over many atoms)."
            )
            suggestions.append(
                f"For large systems, ensure reasonable STRIDE for computationally intensive CVs to avoid unnecessary computational overhead."
                f" (e.g., suggested STRIDE > {DEFAULT_SUGGESTED_STRIDE_FOR_CV})"
            )
    else:
        suggestions.append(
            "System atom count (natoms) not provided. Some optimization suggestions based on system scale may not be available."
        )

    # 2. Analyze specific directives
    has_metad = False
    has_coordination = False

    for action_data in parsed_actions:
        action_name = action_data["action"]
        parameters = action_data["parameters"]
        label = action_data["label"]
        line_num = action_data["line_number"]

        if action_name == "METAD":
            has_metad = True
            suggestions.append(
                f"Line {line_num} ({label or 'METAD'}): "
                "For METAD, recommend explicitly setting GRID_MIN, GRID_MAX, and GRID_BIN parameters to optimize performance and restart behavior."
            )
            pace_str = parameters.get("PACE")
            if pace_str:
                try:
                    pace = int(pace_str)
                    if pace < METAD_RECOMMENDED_MIN_PACE:
                        suggestions.append(
                            f"Line {line_num} ({label or 'METAD'}): PACE parameter ({pace}) is small."
                            f"Consider increasing PACE (e.g. >= {METAD_RECOMMENDED_MIN_PACE}) to reduce metadynamics update frequency, unless there are specific requirements."
                        )
                except ValueError:
                    suggestions.append(
                        f"Line {line_num} ({label or 'METAD'}): PACE parameter '{pace_str}' is not a valid integer."
                    )
            # TODO: Check if SIGMA is too small, BIASFACTOR is too large, etc.

        elif action_name == "PRINT":
            stride_str = parameters.get("STRIDE")
            if stride_str:
                try:
                    stride = int(stride_str)
                    if stride < DEFAULT_SUGGESTED_STRIDE_FOR_PRINT:
                        suggestions.append(
                            f"Line {line_num} (PRINT FILE={parameters.get('FILE','unknown')}): "
                            f"STRIDE ({stride}) is small. For long simulations, consider increasing STRIDE "
                            f"(e.g. >= {DEFAULT_SUGGESTED_STRIDE_FOR_PRINT}) to reduce output file size and I/O overhead."
                        )
                    if simulation_length_steps and stride > 0:
                        num_prints = simulation_length_steps / stride
                        if num_prints > 10000:  # Arbitrarily chosen threshold, indicating many output points may be generated
                             suggestions.append(
                                f"Line {line_num} (PRINT FILE={parameters.get('FILE','unknown')}): "
                                f"Based on simulation length ({simulation_length_steps} steps) and STRIDE ({stride}), "
                                f"approximately {int(num_prints)} data points are expected to be output. Please confirm if this is the desired output volume."
                            )
                except ValueError:
                     suggestions.append(
                        f"Line {line_num} (PRINT FILE={parameters.get('FILE','unknown')}): STRIDE parameter '{stride_str}' is not a valid integer."
                    )
        
        elif action_name == "COORDINATION" or action_name == "COORDINATIONNUMBER":
            has_coordination = True
            if "NLIST" not in parameters and "NL_CUTOFF" not in parameters:
                 suggestions.append(
                    f"Line {line_num} ({label or action_name}): "
                    "For COORDINATION / COORDINATIONNUMBER, if system is large or computation is frequent, "
                    "consider using NLIST and NL_CUTOFF, NL_STRIDE parameters to enable neighbor list for performance optimization."
                )
        
        # TODO: STRIDE suggestions for other CVs (like RMSD over many atoms)
        # This requires knowing which CVs are computationally intensive and whether they define STRIDE

    if not suggestions:
        suggestions.append("Preliminary analysis found no obvious direct performance optimization suggestions. Please combine with specific simulation scenarios and performance analysis tools for in-depth evaluation.")

    return suggestions

# Example usage
if __name__ == "__main__":
    example_input_1 = """
    d: DISTANCE ATOMS=1,2
    METAD ARG=d PACE=50 HEIGHT=1.0 SIGMA=0.1 LABEL=meta
    PRINT ARG=d,meta.bias STRIDE=10 FILE=COLVAR
    """
    print("--- Example 1 (small system, short simulation) ---")
    suggs1 = suggest_plumed_performance_optimizations(example_input_1, natoms=100, simulation_length_steps=10000)
    for s in suggs1: print(s)

    example_input_2 = """
    # Large system
    MOLINFO STRUCTURE=protein.pdb
    WHOLEMOLECULES ENTITY0=1-20000
    c1: COORDINATION GROUPA=1-10000 GROUPB=10001-20000 R_0=0.3
    PRINT ARG=c1 STRIDE=100 FILE=coord.dat
    """
    print("\n--- Example 2 (large system) ---")
    suggs2 = suggest_plumed_performance_optimizations(example_input_2, natoms=20000)
    for s in suggs2: print(s)

    example_input_3 = """
    # Long simulation with frequent print
    d: DISTANCE ATOMS=1,2
    PRINT ARG=d STRIDE=1 FILE=traj.dat
    """
    print("\n--- Example 3 (long simulation, high frequency output) ---")
    suggs3 = suggest_plumed_performance_optimizations(example_input_3, natoms=500, simulation_length_steps=5000000)
    for s in suggs3: print(s)