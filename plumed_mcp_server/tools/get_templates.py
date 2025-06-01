from typing import Optional, Dict, Any
from ..logic.templates import TEMPLATES

async def get_plumed_templates(
    template_type: str,
    system_type: Optional[str] = None  # system_type is optional
) -> Dict[str, Any]:
    """
    Get predefined PLUMED templates.

    Args:
        template_type: Template type, e.g. "protein_folding", "drug_binding", "custom".
        system_type: System type (optional, not directly used for template selection in current version, but reserved for future expansion).

    Returns:
        Dictionary containing template information or error information.
    """
    if template_type == "custom":
        return {
            "success": True,
            "template_name": "custom",
            "description": "Custom template. Please provide your specific requirements to generate or modify template.",
            "template_content": "# Please define your custom PLUMED input here\n# Example: \n# DISTANCE ATOMS=1,2 LABEL=d1",
            "notes": "For 'custom' type, usually requires user to provide more details."
        }

    template_data = TEMPLATES.get(template_type)

    if template_data:
        return {
            "success": True,
            "template_name": template_type,
            "description": template_data.get("description", "N/A"),
            "cvs": template_data.get("cvs"), # May be None
            "bias": template_data.get("bias"), # May be None
            "template_content": template_data.get("template", "# Template content not found"),
            "system_type_received": system_type # Echo back for clarity
        }
    else:
        return {
            "success": False,
            "error": f"Template type '{template_type}' not found.",
            "available_templates": list(TEMPLATES.keys()) + ["custom"],
            "system_type_received": system_type,
            "suggestions": [
                "Please check if the template type you entered is correct.",
                f"Available template types include: {', '.join(list(TEMPLATES.keys()) + ['custom'])}.",
                "If you want to use a custom template, please specify template_type as 'custom'."
            ]
        }

# Note: This tool is not yet registered to the MCP server instance.
# This will be completed in main.py or a dedicated tool registration module.