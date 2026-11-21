import unittest
import pandas as pd
from analise import limpar_vendas, analisar, DADOS

class TestAnalise(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.brutas = pd.read_csv(DADOS/'vendas_brutas.csv',dtype={'pedido':'string'})
        cls.vendas, cls.motivos = limpar_vendas(cls.brutas)
        cls.relatorios = analisar(cls.vendas, pd.read_csv(DADOS/'metas.csv'))

    def test_limpeza(self):
        self.assertEqual(len(self.brutas),214)
        self.assertEqual(len(self.vendas),210)
        self.assertEqual(sum(self.motivos.values()),4)

    def test_pedidos_unicos(self):
        self.assertEqual(self.vendas['pedido'].nunique(),len(self.vendas))

    def test_valores_positivos(self):
        self.assertTrue((self.vendas.quantidade>0).all())
        self.assertTrue((self.vendas.faturamento>0).all())

    def test_conciliacao_canais(self):
        self.assertAlmostEqual(self.vendas.faturamento.sum(),self.relatorios['canais'].faturamento.sum(),places=2)

    def test_conciliacao_produtos(self):
        self.assertAlmostEqual(self.vendas.lucro_bruto.sum(),self.relatorios['produtos'].lucro_bruto.sum(),places=2)

    def test_conciliacao_metas(self):
        self.assertAlmostEqual(self.vendas.faturamento.sum(),self.relatorios['metas'].faturamento.sum(),places=2)

    def test_base_ml_30_dias(self):
        self.assertEqual(len(self.relatorios['diaria_ml']),30)

    def test_lucro_bruto(self):
        v = self.vendas.iloc[0]
        self.assertAlmostEqual(v.lucro_bruto,v.faturamento-v.custo_total,places=2)

    def test_total_metas(self):
        situacoes=set(self.relatorios['metas'].situacao)
        self.assertTrue(situacoes.issubset({'Abaixo','Atingida'}))

if __name__=='__main__': unittest.main()
