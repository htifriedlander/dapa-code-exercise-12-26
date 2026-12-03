import unittest
from unittest.mock import Mock, patch

from fastapi import HTTPException
from fastapi.testclient import TestClient

from src.app import app, get_manifest_metadata_field


class TestGetMetadataFields(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.manifest = {
            "metadata": [
                {
                    "label": {"en": ["Collection"]},
                    "value": {"en": ["milk, ", "cookies"]},
                },
                {
                    "label": {"en": ["Dates / Origin"]},
                    "value": {"en": ["9999", "pluto"]},
                },
            ]
        }

    @patch("src.app.requests.get")
    def test_upper_field_name(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.manifest
        mock_get.return_value = mock_response

        response = self.client.get("/manifests/test-uuid/metadata-field/COLLECTION")

        self.assertEqual(
            response.json(),
            {
                "metadata-field": "Collection",
                "metadata-value": ["milk, ", "cookies"],
            },
        )

    @patch("src.app.requests.get")
    def test_slash_field_name(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.manifest
        mock_get.return_value = mock_response

        response = self.client.get(
            "/manifests/test-uuid/metadata-field/Dates%20%2F%20Origin"
        )

        self.assertEqual(
            response.json(),
            {
                "metadata-field": "Dates / Origin",
                "metadata-value": ["9999", "pluto"],
            },
        )

    def test_empty_field_name(self):
        with self.assertRaises(HTTPException) as context:
            get_manifest_metadata_field("test-uuid", "")

        self.assertEqual(context.exception.status_code, 400)

    @patch("src.app.requests.get")
    def test_field_name_not_found(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = self.manifest
        mock_get.return_value = mock_response

        response = self.client.get("/manifests/test-uuid/metadata-field/the limit does not exist")

        self.assertEqual(response.json()["detail"], "the limit does not exist not found in metadata")


if __name__ == "__main__":
    unittest.main()
