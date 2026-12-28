import unittest

from educacao_financeira import (
    calcular_investimento,
    calcular_planejamento,
    calcular_quitacao_divida,
    formatar_moeda,
    ler_numero,
)


class CalculadorasFinancasTest(unittest.TestCase):
    def test_planejamento_informa_saldo_deficitario(self):
        resultado = calcular_planejamento(1000, 700, 400)
        self.assertEqual(resultado["saldo"], -100)
        self.assertAlmostEqual(resultado["percentual_livre"], -10)

    def test_investimento_sem_rendimento_soma_aportes(self):
        resultado = calcular_investimento(100, 50, 0, 4)
        self.assertEqual(resultado["saldo"], 300)
        self.assertEqual(resultado["rendimento_estimado"], 0)

    def test_investimento_rejeita_prazo_invalido(self):
        with self.assertRaisesRegex(ValueError, "pelo menos um mês"):
            calcular_investimento(0, 100, 8, 0)

    def test_divida_rejeita_pagamento_que_nao_cobre_juros(self):
        with self.assertRaisesRegex(ValueError, "superar os juros"):
            calcular_quitacao_divida(1000, 5, 50)

    def test_divida_calcula_quitacao_e_juros(self):
        resultado = calcular_quitacao_divida(1000, 0, 400)
        self.assertEqual(resultado["meses"], 3)
        self.assertEqual(resultado["total_pago"], 1000)
        self.assertEqual(resultado["total_juros"], 0)
        self.assertEqual(resultado["ultima_parcela"], 200)

    def test_formato_brasileiro_e_moeda(self):
        self.assertEqual(ler_numero("1.234,56", "valor"), 1234.56)
        self.assertEqual(formatar_moeda(1234.56), "R$ 1.234,56")


if __name__ == "__main__":
    unittest.main()
