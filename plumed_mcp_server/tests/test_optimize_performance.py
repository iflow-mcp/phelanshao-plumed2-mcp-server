import pytest
from ..tools.optimize_performance import optimize_plumed_performance

@pytest.mark.asyncio
async def test_optimize_large_system():
    """Test performance optimization suggestions for large system"""
    # No context needed anymore
    plumed_input = "c1: COORDINATION GROUPA=1-1000 R_0=0.3"
    # system_size corresponds to natoms
    result = await optimize_plumed_performance(plumed_input=plumed_input, system_size=20000)
    
    assert result["success"] is True
    assert result["optimizations_applied_directly"] is False
    suggestions = result["suggestions"]
    assert any("System atom count (20000) is large" in s for s in suggestions)
    assert any("NLIST keyword for optimization" in s for s in suggestions)
    assert any("NLIST and NL_CUTOFF, NL_STRIDE parameters to enable neighbor list" in s for s in suggestions)  # For COORDINATION

@pytest.mark.asyncio
async def test_optimize_metad_present():
    """Test suggestions when input contains METAD"""
    # No context needed anymore
    plumed_input = """
    d: DISTANCE ATOMS=1,2
    meta: METAD ARG=d PACE=50 HEIGHT=1.2 SIGMA=0.1
    """
    result = await optimize_plumed_performance(plumed_input=plumed_input)
    
    assert result["success"] is True
    suggestions = result["suggestions"]
    assert any("For METAD, recommend explicitly setting GRID_MIN, GRID_MAX, and GRID_BIN" in s for s in suggestions)
    assert any("PACE parameter (50) is small" in s for s in suggestions)

@pytest.mark.asyncio
async def test_optimize_print_stride_small_for_long_simulation():
    """Test case where PRINT STRIDE is too small and simulation time is long"""
    # No context needed anymore
    plumed_input = "PRINT ARG=d FILE=colvar STRIDE=10"
    # simulation_length corresponds to simulation_length_steps
    result = await optimize_plumed_performance(plumed_input=plumed_input, simulation_length=1000000)
    
    assert result["success"] is True
    suggestions = result["suggestions"]
    assert any("STRIDE (10) is small" in s for s in suggestions)
    assert any("approximately 100000 data points are expected to be output" in s for s in suggestions)

@pytest.mark.asyncio
async def test_optimize_coordination_no_nlist():
    """Test case where COORDINATION does not use NLIST"""
    # No context needed anymore
    plumed_input = "c: COORDINATION ATOMS=1-100 R_0=0.4"
    result = await optimize_plumed_performance(plumed_input=plumed_input, system_size=5000)  # Not large, but NLIST still good
    
    assert result["success"] is True
    suggestions = result["suggestions"]
    assert any("For COORDINATION / COORDINATIONNUMBER, if system is large or computation is frequent" in s for s in suggestions)
    assert any("consider using NLIST and NL_CUTOFF, NL_STRIDE parameters" in s for s in suggestions)

@pytest.mark.asyncio
async def test_optimize_no_obvious_suggestions():
    """Test case with no obvious optimization points"""
    # No context needed anymore
    plumed_input = """
    d: DISTANCE ATOMS=1,2 STRIDE=500
    PRINT ARG=d FILE=colvar STRIDE=2000
    """
    result = await optimize_plumed_performance(plumed_input=plumed_input, system_size=100, simulation_length=100000)
    
    assert result["success"] is True
    suggestions = result["suggestions"]
    # It might still suggest something about natoms not being provided if system_size was None,
    # or a generic "no obvious suggestions" message.
    assert any("Preliminary analysis found no obvious direct performance optimization suggestions" in s for s in suggestions) or \
           any("System atom count (natoms) not provided" in s for s in suggestions if result.get("system_size") is None)


@pytest.mark.asyncio
async def test_optimize_with_no_system_info():
    """Test case without providing system_size and simulation_length"""
    # No context needed anymore
    plumed_input = "d: DISTANCE ATOMS=1,2"
    result = await optimize_plumed_performance(plumed_input=plumed_input)

    assert result["success"] is True
    suggestions = result["suggestions"]
    assert any("System atom count (natoms) not provided" in s for s in suggestions)
    # No specific warnings about print stride based on simulation length if not provided.
    # Should have the generic "no obvious suggestions" or similar if nothing else is triggered.
    is_default_suggestion_present = any("Preliminary analysis found no obvious direct performance optimization suggestions" in s for s in suggestions)
    is_natoms_missing_suggestion_present = any("System atom count (natoms) not provided" in s for s in suggestions)
    assert is_default_suggestion_present or is_natoms_missing_suggestion_present