# Atividade de Teste Unitário com IA

## Função escolhida

dividir(a, b)

## Prompt utilizado

Atue como um professor de Teste de Software.

Tenho a seguinte função Python:

def dividir(a, b):
    return a / b

Quero criar testes unitários usando unittest.

Liste pelo menos 6 cenários de teste para essa função.

Para cada cenário informe:

- nome do cenário;
- entrada;
- resultado esperado;
- tipo do cenário (normal, borda ou erro).

## Cenários sugeridos pela IA

![tabela gerada](prints/{AEF9E836-0E9F-4B04-9686-B49835D3AFE1}.png)

## Análise dos cenários

Todos os cenários foram aceitos.

Os cenários T01, T02, T03 e T06 verificam situações normais de uso da função.

O cenário T04 testa um caso de borda, utilizando o valor zero como dividendo.

O cenário T05 verifica o tratamento de erro esperado quando ocorre divisão por zero, gerando a exceção ZeroDivisionError.

Os cenários cobrem os principais comportamentos da função.

## Código final dos testes

```python
def test_dividir_casos_adicionais(self):
    self.assertEqual(dividir(10, 2), 5)
    self.assertEqual(dividir(5, 2), 2.5)
    self.assertEqual(dividir(-10, 2), -5)
    self.assertEqual(dividir(0, 5), 0)
    self.assertEqual(dividir(-10, -2), 5)

    with self.assertRaises(ZeroDivisionError):
        dividir(10, 0)
```

## Resultado da execução

No terminal:
> python -m unittest discover

![resultadotestes](prints/{F6CF5887-ED61-4B0A-9DC0-409505CE1904}.png)
