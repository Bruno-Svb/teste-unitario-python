import unittest

from calculadora import dividir, multiplicar, somar, subtrair, potencia, calcular_media

class TestCalculadora(unittest.TestCase):

    def test_somar(self):
        self.assertEqual(somar(2, 3), 5)

    def test_subtrair(self):
        self.assertEqual(subtrair(10, 5), 5)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(3, 4), 12)

    def test_dividir(self):
        self.assertEqual(dividir(10, 2), 5)

    def test_dividir_por_zero(self):
        with self.assertRaises(ZeroDivisionError):
            dividir(10, 0)

    def test_potencia(self):
        self.assertEqual(potencia(2, 3), 8)
        self.assertEqual(potencia(5, 0), 1)
        self.assertEqual(potencia(10, 2), 100)

    def test_calcular_media(self):
        self.assertEqual(calcular_media([10, 8, 6]), 8)
        self.assertEqual(calcular_media([2.5, 7.5]), 5.0)
        self.assertEqual(calcular_media([10]), 10)

    def test_calcular_media_lista_vazia(self):
        with self.assertRaises(ValueError):
            calcular_media([])

    def test_dividir_casos_adicionais(self):
        self.assertEqual(dividir(10, 2), 5)
        self.assertEqual(dividir(5, 2), 2.5)
        self.assertEqual(dividir(-10, 2), -5)
        self.assertEqual(dividir(0, 5), 0)
        self.assertEqual(dividir(-10, -2), 5)

        with self.assertRaises(ZeroDivisionError):
            dividir(10, 0)

if __name__ == "__main__":
    unittest.main()