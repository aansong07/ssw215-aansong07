import base64
from unittest.mock import MagicMock, patch

from github_service import fetch_readme


@patch("github_service.requests.get")
def test_fetch_readme_returns_at_most_4000_characters(mock_get):
    fake_readme = "x" * 5000
    response = MagicMock()
    response.status_code = 200
    response.ok = True
    response.json.return_value = {
        "encoding": "base64",
        "content": base64.b64encode(fake_readme.encode("utf-8")).decode("ascii"),
    }
    mock_get.return_value = response

    readme = fetch_readme("owner", "repo")

    assert len(readme) == 4000
