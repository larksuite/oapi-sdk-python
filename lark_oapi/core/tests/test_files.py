import httpx
import pytest

from lark_oapi.core.utils import Files


def test_parse_file_name_from_httpx_response():
    response = httpx.Response(200, headers={
        "Content-Disposition": "attachment; filename*=UTF-8''%E8%AE%BE%E8%AE%A1.png",
    })
    # Transport.aexecute converts httpx headers to a plain dict.
    assert Files.parse_file_name(dict(response.headers)) == "设计.png"


@pytest.mark.parametrize("name", ["Content-Disposition", "cOnTeNt-dIsPoSiTiOn"])
def test_parse_file_name_is_case_insensitive(name):
    assert Files.parse_file_name({name: 'attachment; filename="cover.png"'}) == "cover.png"


def test_parse_file_name_without_content_disposition():
    assert Files.parse_file_name({"Content-Type": "image/png"}) is None
