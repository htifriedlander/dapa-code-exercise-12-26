import requests
from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/manifests/{uuid}")
def get_manifest(uuid: str) -> dict:
    response = requests.get(f"https://api-collections.nypl.org/manifests/{uuid}")
    response.raise_for_status()
    return {
        "manifest": response.json(),
    }


# use {field_name:path} to capture slashes in the metadata field name
# this captures everything after metadata-field, though
@app.get("/manifests/{uuid}/metadata-field/{field_name:path}")
def get_manifest_metadata_field(uuid: str, field_name: str) -> dict:
    """
    This function returns values corresponding to a key in the metadata for a specific UUID.
    It does the following:
        1. Normalizes the field name (strips whitespaces, and readies for case comparison)
        2. Gets the manifest by UUID
        3. Looks for the field name (label) in the nested metadata field
        4. Normalizes each field name in the metadata and compares with the original field name
    """
    normalized_field_name = field_name.strip().casefold()

    if not field_name:
        raise HTTPException(status_code=400, detail="Field name cannot be empty")

    response = requests.get(f"https://api-collections.nypl.org/manifests/{uuid}")
    response.raise_for_status()

    metadata_fields = response.json().get(
        "metadata", []
    )  # list default handles a manifest with no metadata
    final_field = _get_metadata_field_object(metadata_fields, normalized_field_name)

    if not final_field:
        # If the field name is not found in the metadata, raise a 404
        raise HTTPException(
            status_code=404, detail=f"{field_name} not found in metadata"
        )

    return final_field


def _get_metadata_field_object(
    metadata_fields: list[dict], field_name, lang: str = "en"
) -> dict | None:
    """
    This is a helper function to look for a field in the nested structure of the metadata fields.
    """
    for item in metadata_fields:
        # Every label can contain multiple languages, and each language can contain multiple label values
        for label in item["label"][lang]:
            # normalize the label for comparison
            normalized_label = label.strip().casefold()
            if field_name == normalized_label:
                # FastAPI automatically converts to JSON
                return {
                    "metadata-field": label,
                    "metadata-value": item["value"][lang],
                }
    return None
