from unittest.mock import Mock

import pytest
import requests

from web_info_extractor.extractor import WebInfoExtractor
from web_info_extractor.parser import PageInfo

URL = "https://example.test/"


@pytest.fixture
def get(monkeypatch):
    mock_get = Mock(spec=requests.get)
    monkeypatch.setattr(requests, "get", mock_get)
    return mock_get


def test_fetch_checks_status_and_uses_default_timeout(get):
    response = WebInfoExtractor().fetch(URL)

    get.assert_called_once_with(URL, timeout=10.0)
    assert response is get.return_value
    response.raise_for_status.assert_called_once_with()


def test_extract_uses_final_url_after_redirect(get):
    get.return_value.url = "https://other.test/docs/"
    get.return_value.content = b'<title>Docs</title><a href="start">Start</a>'

    page = WebInfoExtractor(timeout=2.5).extract(URL)

    get.assert_called_once_with(URL, timeout=2.5)
    assert page == PageInfo("Docs", ["https://other.test/docs/start"])


def test_http_error_propagates_before_parsing(get):
    get.return_value.raise_for_status.side_effect = requests.HTTPError("404")
    with pytest.raises(requests.HTTPError, match="404"):
        WebInfoExtractor().extract(URL)


@pytest.mark.parametrize("error", [requests.ConnectionError, requests.Timeout])
def test_request_failure_propagates(get, error):
    get.side_effect = error("request failed")
    with pytest.raises(error, match="request failed"):
        WebInfoExtractor().extract(URL)
    get.assert_called_once_with(URL, timeout=10.0)
