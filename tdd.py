import unittest

from testTDD import adicaoOperacao, subtracaoOperacao

class MyTest(unittest.TestCase):
    def test_add(self):
        resultado = adicaoOperacao(num_1=5, num_2=10)
        self.assertEqual(resultado, 15)

    def test_subtracao(self):
        resultadoSubtracao = subtracaoOperacao(num_1=10, num_2=5)
        self.assertEqual(resultadoSubtracao, 5)

unittest.main()