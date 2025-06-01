import pytest
from ..tools.validate_syntax import validate_plumed_syntax

@pytest.mark.asyncio
async def test_validate_correct_simple_input():
    """Test a simple and correct PLUMED input"""
    # No context needed anymore
    plumed_input = """
    d: DISTANCE ATOMS=1,2
    METAD ARG=d PACE=100 HEIGHT=1.0 SIGMA=0.1 LABEL=meta
    PRINT ARG=d,meta.bias FILE=COLVAR STRIDE=100
    """
    result = await validate_plumed_syntax(plumed_input=plumed_input)
    
    assert result["success"] is True
    assert not result["errors"]
    # Warnings might appear for @replicas if not number_of_replicas is given, but not in this simple case.
    # assert not result["warnings"] # Be more specific if needed
    assert result["parsed_lines_count"] == 3

@pytest.mark.asyncio
async def test_validate_unknown_action():
    """Test input containing unknown action"""
    # No context needed anymore
    plumed_input = "d: UNKNOWN_ACTION ATOMS=1,2"
    result = await validate_plumed_syntax(plumed_input=plumed_input)
    
    assert result["success"] is False
    assert len(result["errors"]) == 1
    assert "Unknown or unsupported PLUMED action 'UNKNOWN_ACTION'" in result["errors"][0]

@pytest.mark.asyncio
async def test_validate_duplicate_label():
    """Test input containing duplicate labels"""
    # No context needed anymore
    plumed_input = """
    d1: DISTANCE ATOMS=1,2
    d1: DISTANCE ATOMS=3,4
    """
    result = await validate_plumed_syntax(plumed_input=plumed_input)
    
    assert result["success"] is False
    assert len(result["errors"]) == 1
    assert "Label 'd1' is defined multiple times" in result["errors"][0]

@pytest.mark.asyncio
async def test_validate_undefined_arg_reference():
    """Test ARG referencing undefined label"""
    # No context needed anymore
    plumed_input = "m: METAD ARG=un_cv PACE=100 HEIGHT=1.0 SIGMA=0.1"
    result = await validate_plumed_syntax(plumed_input=plumed_input)
    
    assert result["success"] is True # Undefined ARG is a warning, not an error for success=False
    assert not result["errors"]
    assert len(result["warnings"]) >= 1
    assert "Label 'un_cv' in ARG parameter may be undefined" in result["warnings"][0]

@pytest.mark.asyncio
async def test_validate_undefined_group_reference():
    """Test ATOMS=@group referencing undefined group"""
    # No context needed anymore
    plumed_input = "d: DISTANCE ATOMS=@undefined_group,10"
    result = await validate_plumed_syntax(plumed_input=plumed_input)
    
    assert result["success"] is True # Undefined group is a warning
    assert not result["errors"]
    assert len(result["warnings"]) >= 1
    assert "Group '@undefined_group' referenced in parameter" in result["warnings"][0] and "may be undefined" in result["warnings"][0]

@pytest.mark.asyncio
async def test_validate_correct_group_usage():
    """Test correct group definition and usage"""
    # No context needed anymore
    plumed_input = """
    g1: GROUP ATOMS=1-5
    d: DISTANCE ATOMS=@g1,10
    """
    result = await validate_plumed_syntax(plumed_input=plumed_input)
    assert result["success"] is True
    assert not result["errors"]
    # Depending on default notes, warnings might be empty or contain "未提供副本数量..."
    # For this specific test, we expect no validation-specific warnings.
    specific_warnings = [w for w in result["warnings"] if "replica count" not in w]
    assert not specific_warnings


@pytest.mark.asyncio
async def test_validate_replicas_syntax_no_nreplicas_provided():
    """Test @replicas syntax without providing nreplicas for validation"""
    # No context needed anymore
    plumed_input = "r: RESTRAINT ARG=d AT=@replicas:1.0,2.0 KAPPA=10"
    result = await validate_plumed_syntax(plumed_input=plumed_input, number_of_replicas=None)
    
    assert result["success"] is True # No hard error
    assert len(result["warnings"]) >= 1
    assert "uses @replicas syntax, but total replica count (nreplicas) not provided for validation" in result["warnings"][0]
    assert result["number_of_replicas_provided_for_validation"] is None

@pytest.mark.asyncio
async def test_validate_replicas_syntax_nreplicas_match():
    """Test @replicas syntax with nreplicas matching value count"""
    # No context needed anymore
    plumed_input = "r: RESTRAINT ARG=d AT=@replicas:1.0,2.0,3.0 KAPPA=10"
    result = await validate_plumed_syntax(plumed_input=plumed_input, number_of_replicas=3)

    assert result["success"] is True
    # Check that there are no warnings related to replica count mismatch
    mismatch_warning_present = any("does not match" in w for w in result["warnings"])
    assert not mismatch_warning_present
    assert result["number_of_replicas_provided_for_validation"] == 3

@pytest.mark.asyncio
async def test_validate_replicas_syntax_nreplicas_mismatch():
    """Test @replicas syntax with nreplicas not matching value count"""
    # No context needed anymore
    plumed_input = "r: RESTRAINT ARG=d AT=@replicas:1.0,2.0 KAPPA=10"
    result = await validate_plumed_syntax(plumed_input=plumed_input, number_of_replicas=3)
    
    assert result["success"] is True # Mismatch is a warning
    assert len(result["warnings"]) >= 1
    assert "does not match provided replica count (3)" in result["warnings"][0]
    assert result["number_of_replicas_provided_for_validation"] == 3

@pytest.mark.asyncio
async def test_validate_empty_input():
    """Test empty input"""
    # No context needed anymore
    plumed_input = ""
    result = await validate_plumed_syntax(plumed_input=plumed_input)
    assert result["success"] is True
    assert not result["errors"]
    assert result["parsed_lines_count"] == 0

@pytest.mark.asyncio
async def test_validate_input_with_only_comments():
    """Test input with only comments"""
    # No context needed anymore
    plumed_input = """
    # This is a comment
    # Another comment
    """
    result = await validate_plumed_syntax(plumed_input=plumed_input)
    assert result["success"] is True
    assert not result["errors"]
    assert result["parsed_lines_count"] == 0 # Parsed lines here means action lines