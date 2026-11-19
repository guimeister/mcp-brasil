"""Erros do DataJud viram mensagens claras (ToolError), sem travar."""

import httpx
import pytest
import respx
from fastmcp.exceptions import ToolError

from mcp_brasil.data.datajud import client

URL = "https://api-publica.datajud.cnj.jus.br/api_publica_tjsp/_search"


@pytest.mark.asyncio
@respx.mock
async def test_429_sobrecarga() -> None:
    respx.post(URL).mock(return_value=httpx.Response(429, json={"status": 429}))
    with pytest.raises(ToolError, match="sobrecarregado"):
        await client._post(URL, {})


@pytest.mark.asyncio
@respx.mock
async def test_timeout() -> None:
    respx.post(URL).mock(side_effect=httpx.ReadTimeout("lento"))
    with pytest.raises(ToolError, match="não respondeu"):
        await client._post(URL, {})


@pytest.mark.asyncio
@respx.mock
async def test_chave_recusada() -> None:
    respx.post(URL).mock(return_value=httpx.Response(401))
    with pytest.raises(ToolError, match="chave"):
        await client._post(URL, {})
