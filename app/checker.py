import time

import httpx


def checar_url(url: str, timeout: float = 10.0) -> dict:
    """Acessa a URL e devolve o resultado da checagem em um dicionário."""
    inicio = time.perf_counter()
    try:
        resposta = httpx.get(url, timeout=timeout, follow_redirects=False)
    except httpx.TimeoutException:
        return {"ok": False, "status_code": None, "tempo_ms": None, "erro": "tempo esgotado"}
    except httpx.HTTPError:
        return {"ok": False, "status_code": None, "tempo_ms": None, "erro": "falha de conexão"}

    tempo_ms = int((time.perf_counter() - inicio) * 1000)
    return {
        "ok": 200 <= resposta.status_code < 400,
        "status_code": resposta.status_code,
        "tempo_ms": tempo_ms,
        "erro": None,
    }