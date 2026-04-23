"""Test that header values containing trailing newline characters are
properly rejected by the requests library's own header validation,
rather than being passed through to lower-level HTTP libraries."""

import pytest
import requests
from requests.exceptions import InvalidHeader


class TestHeaderTrailingNewlineValidation:
    """Verify that header values ending with a newline are caught during
    request preparation, not deferred to the transport layer."""

    def test_header_value_with_trailing_newline_rejected(self):
        """A bytes header value ending with \\n must raise InvalidHeader
        during prepare_headers, not slip through validation."""
        with pytest.raises(InvalidHeader):
            requests.get(
                "http://localhost:0/",
                headers={b"foo": b"bar\n"},
            )
