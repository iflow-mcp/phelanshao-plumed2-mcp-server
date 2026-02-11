# This file contains predefined PLUMED templates

TEMPLATES = {
    "protein_folding": {
        "description": "Protein folding research template",
        "cvs": ["RMSD", "GYRATION", "ALPHABETA"],
        "bias": "METAD",
        "template": """
# Protein folding metadynamics simulation
MOLINFO STRUCTURE=reference.pdb

# Structural collective variables
rmsd: RMSD REFERENCE=reference.pdb TYPE=OPTIMAL
rg: GYRATION ATOMS=@protein
alpha: ALPHARMSD RESIDUES=all

# Metadynamics bias
metad: METAD ARG=rmsd,rg PACE=500 HEIGHT=1.2 SIGMA=0.1,0.05 BIASFACTOR=10 TEMP=300

# Output
PRINT ARG=rmsd,rg,alpha,metad.bias STRIDE=100 FILE=COLVAR
        """
    },
    "drug_binding": {
        "description": "Drug binding research template",
        "template": """
# Drug binding free energy calculation template
# Users can modify according to specific system and requirements

# Example: Define pocket-ligand distance as CV
# pocket_ligand_distance: DISTANCE ATOMS1=@pocket_atoms ATOMS2=@ligand_atoms

# Example: Use enhanced sampling methods (like UMBRELLA SAMPLING or METAD)
# restraint: RESTRAINT ARG=pocket_ligand_distance KAPPA=100 AT=0.5

# Output relevant variables
# PRINT ARG=pocket_ligand_distance,restraint.bias STRIDE=100 FILE=COLVAR_binding
        """
    },
    "phase_transitions": {
        "description": "Phase transition research template",
        "template": """
# Phase transition research template
# For example, calculate system density or order parameters

# Define relevant collective variables
# density: DENSITY SPECIES=@all_atoms

# May use metadynamics or other enhanced sampling methods
# metad_density: METAD ARG=density PACE=200 HEIGHT=0.5 SIGMA=0.01

# PRINT ARG=density,metad_density.bias STRIDE=100 FILE=COLVAR_phase
        """
    },
    "nucleation": {
        "description": "Nucleation research template",
        "template": """
# Nucleation research template
# Usually focuses on cluster size or local order parameters

# Define cluster size or related CV
# cluster_size: CLUSTER_PROPERTIES NLOW=0.1 NHIGH=0.3

# Use appropriate bias method
# bias_cluster: RESTRAINT ARG=cluster_size KAPPA=50 AT=10

# PRINT ARG=cluster_size,bias_cluster.bias STRIDE=100 FILE=COLVAR_nucleation
        """
    }
    # "custom" template type will be provided by user or dynamically generated, no specific template content predefined here
}

# More templates can be added here