import os

import pytest

from backend.services.openai_service import generate_response


pytestmark = pytest.mark.skipif(
    not os.getenv("OPENAI_API_KEY"),
    reason="OPENAI_API_KEY is not set",
)


def test_generate_response_returns_text_from_openai():
    response = generate_response("Reply with exactly: integration-ok")

    assert isinstance(response, str)
    assert response.strip()
