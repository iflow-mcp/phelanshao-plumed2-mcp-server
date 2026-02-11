import pytest
from ..tools.generate_input import generate_plumed_input

@pytest.mark.asyncio
async def test_generate_simple_cv():
    """Test generating input with only simple CVs"""
    # No context needed anymore
    request = {
        "simulation_type": "analysis",
        "collective_variables": [
            {"type": "DISTANCE", "atoms": [1, 2], "label": "d1"}
        ]
    }
    result = await generate_plumed_input(**request)
    
    assert result["success"] is True
    assert "d1: DISTANCE ATOMS=1,2" in result["plumed_input"]
    assert "Collective Variables and Group Definitions" in result["plumed_input"] # cv_generator adds this
    assert "Bias Method Definition" not in result["plumed_input"] # No bias requested
    assert "PRINT" not in result["plumed_input"] # No output requested

@pytest.mark.asyncio
async def test_generate_cv_and_metad():
    """Test generating CV and METAD bias"""
    # No context needed anymore
    request = {
        "simulation_type": "metadynamics",
        "collective_variables": [
            {"type": "DISTANCE", "atoms": [1, 2], "label": "d1"},
            {"type": "ANGLE", "atoms": [1, 2, 3], "label": "a1"}
        ],
        "bias_method": {
            "type": "METAD",
            "parameters": {
                "PACE": 500, "HEIGHT": 1.2, "SIGMA": "0.1,0.05", "LABEL": "myMeta"
            }
        }
    }
    result = await generate_plumed_input(**request)
    
    assert result["success"] is True
    assert "d1: DISTANCE ATOMS=1,2" in result["plumed_input"]
    assert "a1: ANGLE ATOMS=1,2,3" in result["plumed_input"]
    assert "myMeta: METAD ARG=d1,a1 PACE=500 HEIGHT=1.2 SIGMA=0.1,0.05" in result["plumed_input"]
    assert "Bias Method Definition" in result["plumed_input"]

@pytest.mark.asyncio
async def test_generate_with_molinfo_and_output():
    """Test including MOLINFO and PRINT output"""
    # No context needed anymore
    request = {
        "simulation_type": "restraints",
        "collective_variables": [
            {"type": "DISTANCE", "atoms": [10, 20], "label": "dist_ab"}
        ],
        "system_info": {
            "pdb_file": "system.pdb"
        },
        "output_requirements": {
            "filename": "MY_COLVAR",
            "stride": 200,
            "variables": ["dist_ab", "time"] # 'time' is a special variable
        }
    }
    result = await generate_plumed_input(**request)
    
    assert result["success"] is True
    assert "MOLINFO STRUCTURE=system.pdb" in result["plumed_input"]
    assert "dist_ab: DISTANCE ATOMS=10,20" in result["plumed_input"]
    assert "PRINT ARG=dist_ab,time FILE=MY_COLVAR STRIDE=200" in result["plumed_input"]
    assert "Output Section" in result["plumed_input"]

@pytest.mark.asyncio
async def test_generate_with_group_definition_and_usage():
    """Test GROUP definition and usage in CV"""
    # No context needed anymore
    request = {
        "simulation_type": "analysis",
        "collective_variables": [
            {"type": "GROUP", "atoms": ["1-10"], "label": "g_alpha"},
            {"type": "DISTANCE", "atoms": ["@g_alpha", 15], "label": "d_g_15"}
        ]
    }
    result = await generate_plumed_input(**request)
    
    assert result["success"] is True
    # cv_generator puts groups first
    expected_order_part = "g_alpha: GROUP ATOMS=1-10\n\nd_g_15: DISTANCE ATOMS=@g_alpha,15"
    # Normalize newlines for comparison if necessary, or check parts
    assert "g_alpha: GROUP ATOMS=1-10" in result["plumed_input"]
    assert "d_g_15: DISTANCE ATOMS=@g_alpha,15" in result["plumed_input"]
    assert result["plumed_input"].index("g_alpha: GROUP") < result["plumed_input"].index("d_g_15: DISTANCE")


@pytest.mark.asyncio
async def test_generate_with_replicas_syntax_in_bias():
    """Test using @replicas syntax in bias parameters"""
    # No context needed anymore
    request = {
        "simulation_type": "metadynamics",
        "collective_variables": [{"type": "DISTANCE", "atoms": [1,2], "label": "d"}],
        "bias_method": {
            "type": "RESTRAINT",
            "parameters": {
                "ARG": "d",
                "AT": "@replicas:0.5,1.0,1.5", # Provided as string
                "KAPPA": 100
            }
        },
        "system_info": {"replicas": 3} # For context, though generator doesn't use it directly
    }
    result = await generate_plumed_input(**request)
    
    assert result["success"] is True
    assert "restraint: RESTRAINT ARG=d AT=@replicas:0.5,1.0,1.5 KAPPA=100" in result["plumed_input"]

@pytest.mark.asyncio
async def test_generate_missing_collective_variables():
    """Test missing required collective_variables"""
    # No context needed anymore
    request = {
        "simulation_type": "analysis",
        "collective_variables": [] # Empty or None
    }
    result = await generate_plumed_input(simulation_type=request["simulation_type"], collective_variables=request["collective_variables"])
    
    assert result["success"] is False
    assert "error" in result
    assert "Collective variables (collective_variables) are required" in result["error"]

@pytest.mark.asyncio
async def test_generate_cv_with_parameters():
    """Test CV definition with parameters"""
    # No context needed anymore
    request = {
        "simulation_type": "analysis",
        "collective_variables": [
            {"type": "RMSD", "atoms": ["1-100"], "label": "r1", "parameters": {"REFERENCE": "ref.pdb", "TYPE": "OPTIMAL"}}
        ]
    }
    result = await generate_plumed_input(**request)
    assert result["success"] is True
    assert "r1: RMSD ATOMS=1-100 REFERENCE=ref.pdb TYPE=OPTIMAL" in result["plumed_input"]

# TODO: Add tests for more complex scenarios, error handling in sub-generators, etc.