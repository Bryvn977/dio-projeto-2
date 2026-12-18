import json
from pathlib import Path
import unittest
from collections import Counter
from src.criptografia_demo import demonstrar
from src.modelos import modelo_disponibilidade, modelo_captura, classificar, avaliar


class TesteLaboratorio(unittest.TestCase):
    def test_criptografia_mensagem(self):
        self.assertTrue(all(demonstrar().values()))

    def test_indisponibilidade_apenas_estados(self):
        dados = modelo_disponibilidade()
        self.assertEqual(len(dados["incidente"]), 3)
        self.assertTrue(all("simulado" in v for v in dados["incidente"].values()))

    def test_restauracao_modelo(self):
        dados = modelo_disponibilidade()
        self.assertEqual(dados["antes"], dados["depois"])

    def test_eventos_predefinidos(self):
        dados = modelo_captura()
        self.assertEqual(dados["quantidade"], 4)
        self.assertTrue(dados["envio_externo"].startswith("NAO REALIZADO"))

    def test_regra_impacto(self):
        self.assertEqual(classificar(["alteracoes_simuladas"] * 3 + ["aviso_incidente"]), ["impacto_disponibilidade"])

    def test_regra_captura(self):
        self.assertEqual(classificar(["entrada_suspeita_simulada", "registro_simulado", "saida_simulada"]), ["risco_captura_dados"])

    def test_evento_normal(self):
        self.assertEqual(classificar(["entrada_normal"]), [])

    def test_matriz_confusao(self):
        arquivo = Path(__file__).resolve().parents[1] / "dados/cenarios.json"
        casos = json.loads(arquivo.read_text(encoding="utf-8"))
        resultado = Counter(linha["avaliacao"] for linha in avaliar(casos))
        self.assertEqual(resultado, {"VP": 2, "VN": 2, "FP": 1, "FN": 1})


if __name__ == "__main__":
    unittest.main()
