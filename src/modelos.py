"""Modelos de estados e eventos inventados, sem acesso a arquivos pessoais ou rede."""
from collections import Counter

REGISTROS = ("documento_demo", "relatorio_demo", "foto_demo")
EVENTOS_TECLADO = ("TECLA_DEMO_A", "TECLA_DEMO_B", "TECLA_DEMO_C", "ENTER_DEMO")


def modelo_disponibilidade():
    # Os itens abaixo são rótulos em um dicionário, não caminhos de arquivos.
    original = {nome: "disponivel" for nome in REGISTROS}
    incidente = dict.fromkeys(REGISTROS, "indisponivel (simulado)")
    recuperado = original.copy()
    return {
        "antes": original,
        "incidente": incidente,
        "depois": recuperado,
        "aviso": "SIMULACAO: dados ficticios indisponiveis; acione a equipe de seguranca. Nenhum pagamento solicitado.",
    }


def modelo_captura():
    # Eventos artificiais constantes: nenhuma leitura do teclado real.
    return {
        "eventos_ficticios": list(EVENTOS_TECLADO),
        "quantidade": len(EVENTOS_TECLADO),
        "envio_externo": "NAO REALIZADO; evento representado apenas como dado ficticio",
    }


def classificar(eventos):
    """Classificação didática de rótulos sintéticos, não coleta de telemetria real."""
    sinais = Counter(eventos)
    regras = []
    if sinais["alteracoes_simuladas"] >= 3 and sinais["aviso_incidente"]:
        regras.append("impacto_disponibilidade")
    if sinais["entrada_suspeita_simulada"] and sinais["registro_simulado"] and sinais["saida_simulada"]:
        regras.append("risco_captura_dados")
    return regras


def avaliar(casos):
    linhas = []
    for caso in casos:
        regras = classificar(caso["eventos"])
        esperado = caso["suspeito"]
        previsto = bool(regras)
        grupo = ("VP" if esperado else "FP") if previsto else ("FN" if esperado else "VN")
        linhas.append({
            "cenario": caso["nome"],
            "esperado": "suspeito" if esperado else "normal",
            "classificado": "suspeito" if previsto else "normal",
            "regras": "; ".join(regras) or "nenhuma",
            "avaliacao": grupo,
        })
    return linhas
