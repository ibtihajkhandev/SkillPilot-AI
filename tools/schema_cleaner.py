import copy
from typing import Type
from pydantic import BaseModel

def clean_gemini_schema(schema_dict):
    """
    Recursively strips 'default' and 'title' from JSON schemas.
    Also programmatically resolves $defs/$refs and flattens optional/union anyOf types
    to ensure full compatibility with the Gemini API response_schema parameter.
    """
    if not isinstance(schema_dict, dict):
        return schema_dict
        
    # 1. Resolve definitions if any are present at the root level
    defs = schema_dict.pop("$defs", {}) or schema_dict.pop("definitions", {})
    
    def resolve_and_clean(sub_schema):
        if not isinstance(sub_schema, dict):
            return sub_schema
            
        # Resolve references inline
        if "$ref" in sub_schema:
            ref_path = sub_schema.pop("$ref")
            ref_name = ref_path.split("/")[-1]
            if ref_name in defs:
                definition = resolve_and_clean(copy.deepcopy(defs[ref_name]))
                sub_schema.update(definition)

        # Handle 'anyOf' optional types (flatten to single type + nullable)
        if "anyOf" in sub_schema:
            any_of = sub_schema.pop("anyOf")
            non_null_types = [t for t in any_of if isinstance(t, dict) and t.get("type") != "null"]
            if non_null_types:
                actual_type_dict = resolve_and_clean(copy.deepcopy(non_null_types[0]))
                sub_schema.update(actual_type_dict)
                sub_schema["nullable"] = True

        # Remove the invalid metadata keys
        sub_schema.pop("default", None)
        sub_schema.pop("title", None)
        
        # Recursively clean nested objects and arrays
        for key, val in list(sub_schema.items()):
            if isinstance(val, dict):
                resolve_and_clean(val)
            elif isinstance(val, list):
                for item in val:
                    if isinstance(item, dict):
                        resolve_and_clean(item)
        return sub_schema

    return resolve_and_clean(schema_dict)

def get_cleaned_schema(model: Type[BaseModel]) -> dict:
    """
    Generates JSON schema from a Pydantic model and cleans it to be fully compatible
    with Gemini's response_schema parameter.
    """
    schema = model.model_json_schema()
    return clean_gemini_schema(schema)
