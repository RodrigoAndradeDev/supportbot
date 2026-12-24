import pytest
import gemini_client


@pytest.mark.parametrize("resposta_ia, esperado", [
    ('["financeiro"]', ["financeiro"]),
    ('["suporte_tecnico"]', ["suporte_tecnico"]),
    ('["cadastro_acesso"]', ["cadastro_acesso"]),
    ('["comercial"]', ["comercial"]),
    ('["generalista"]', []),
    ('["financeiro", "suporte_tecnico"]', 
     ["financeiro", "suporte_tecnico"])
])
def test_classificacao_valida(monkeypatch, resposta_ia, esperado):
    monkeypatch.setattr(
        gemini_client,
        "gerar_resposta",
        lambda mensagem: resposta_ia
    )

    resultado = gemini_client.classificar_mensagem_ia("Mensagem teste")

    assert resultado == esperado


@pytest.mark.parametrize("resposta_ia", [
    '["administrador"]',
    '["financeiro", "financeiro"]',
    '["generalista", "comercial"]',
    '[123]',
    '[]',
    '"financeiro"',
    '{"setor": "financeiro"}',
    'null',
    'JSON inválido'
])
def test_classificacao_invalida(monkeypatch, resposta_ia):
    monkeypatch.setattr(
        gemini_client,
        "gerar_resposta",
        lambda mensagem: resposta_ia
    )

    with pytest.raises(ValueError):
        gemini_client.classificar_mensagem_ia("Mensagem teste")