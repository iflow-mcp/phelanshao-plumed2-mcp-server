import pytest
from ..tools.get_templates import get_plumed_templates
from ..logic.templates import TEMPLATES  # To verify against actual templates

@pytest.mark.asyncio
async def test_get_existing_template():
    """Test getting an existing template (e.g. protein_folding)"""
    # No context needed anymore
    template_type = "protein_folding"
    result = await get_plumed_templates(template_type=template_type)

    assert result["success"] is True
    assert result["template_name"] == template_type
    assert result["description"] == TEMPLATES[template_type]["description"]
    assert result["template_content"] == TEMPLATES[template_type]["template"]
    assert "cvs" in result
    assert "bias" in result

@pytest.mark.asyncio
async def test_get_another_existing_template():
    """Test getting another existing template (e.g. drug_binding)"""
    # No context needed anymore
    template_type = "drug_binding"
    result = await get_plumed_templates(template_type=template_type)

    assert result["success"] is True
    assert result["template_name"] == template_type
    assert result["description"] == TEMPLATES[template_type]["description"]
    assert result["template_content"] == TEMPLATES[template_type]["template"]

@pytest.mark.asyncio
async def test_get_custom_template():
    """Test getting "custom" template type"""
    # No context needed anymore
    template_type = "custom"
    result = await get_plumed_templates(template_type=template_type)

    assert result["success"] is True
    assert result["template_name"] == "custom"
    assert "Custom template" in result["description"]
    assert "# Please define your custom PLUMED input here" in result["template_content"]

@pytest.mark.asyncio
async def test_get_non_existing_template():
    """Test getting a non-existing template"""
    # No context needed anymore
    template_type = "non_existent_template_type"
    result = await get_plumed_templates(template_type=template_type)

    assert result["success"] is False
    assert "error" in result
    assert template_type in result["error"]
    assert "available_templates" in result
    assert "protein_folding" in result["available_templates"]
    assert "custom" in result["available_templates"]

@pytest.mark.asyncio
async def test_get_template_with_system_type():
    """Test getting template while passing system_type (currently doesn't affect selection, but should be echoed)"""
    # No context needed anymore
    template_type = "protein_folding"
    system_type_provided = "globular_protein"
    result = await get_plumed_templates(template_type=template_type, system_type=system_type_provided)

    assert result["success"] is True
    assert result["template_name"] == template_type
    assert result["system_type_received"] == system_type_provided

# Can add more test cases, e.g. testing all predefined templates in TEMPLATES dictionary
@pytest.mark.asyncio
@pytest.mark.parametrize("defined_template_type", list(TEMPLATES.keys()))
async def test_all_defined_templates(defined_template_type: str):
    """Parameterized test for all templates defined in TEMPLATES"""
    # No context needed anymore
    result = await get_plumed_templates(template_type=defined_template_type)

    assert result["success"] is True
    assert result["template_name"] == defined_template_type
    assert result["description"] == TEMPLATES[defined_template_type]["description"]
    assert result["template_content"] == TEMPLATES[defined_template_type]["template"]