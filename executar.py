"""Gera somente relatórios educacionais locais a partir de dados preparados."""
from collections import Counter
from pathlib import Path
import csv
import json
from src.criptografia_demo import demonstrar
from src.modelos import modelo_disponibilidade, modelo_captura, avaliar

ROOT = Path(__file__).resolve().parent


def main():
    casos = json.loads((ROOT / "dados/cenarios.json").read_text(encoding="utf-8"))
    saida = ROOT / "resultados"
    saida.mkdir(exist_ok=True)
    cripto = demonstrar()
    disponibilidade = modelo_disponibilidade()
    captura = modelo_captura()
    linhas = avaliar(casos)
    with (saida / "classificacao.csv").open("w", encoding="utf-8", newline="") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=list(linhas[0]))
        writer.writeheader()
        writer.writerows(linhas)
    (saida / "disponibilidade.json").write_text(json.dumps(disponibilidade, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (saida / "registro-ficticio.txt").write_text(
        "EVENTOS PREDEFINIDOS; NENHUMA CAPTURA REAL.\n" +
        "\n".join(captura["eventos_ficticios"]) + "\n" + captura["envio_externo"] + "\n",
        encoding="utf-8",
    )
    (saida / "aviso-simulado.txt").write_text(disponibilidade["aviso"] + "\n", encoding="utf-8")
    print("LABORATORIO DIDATICO OFFLINE")
    print("Criptografia de mensagem fixa em memoria:")
    for nome, resultado in cripto.items():
        print(f"  {nome}: {'OK' if resultado else 'FALHA'}")
    print(f"Disponibilidade simulada: {len(disponibilidade['antes'])} registros, {len(disponibilidade['depois'])} recuperados")
    print(f"Eventos de teclado predefinidos: {captura['quantidade']}; nenhuma captura real ou envio.")
    contagem = Counter(linha["avaliacao"] for linha in linhas)
    print(f"Cenarios de deteccao: {len(linhas)}")
    print("VP={VP}; VN={VN}; FP={FP}; FN={FN}".format(**contagem))
    print(f"Acuracia no conjunto ficticio: {(contagem['VP'] + contagem['VN']) / len(linhas):.1%}")
    assert all(cripto.values())
    assert disponibilidade["antes"] == disponibilidade["depois"]


if __name__ == "__main__":
    main()
