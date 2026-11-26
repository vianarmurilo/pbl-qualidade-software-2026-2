# Registro do ciclo de TDD

## Comportamento escolhido

cobrar R$ 2 por km excedente quando a distância passa de 3 km (4 km e pedido de R$ 50 deve dar R$ 7)

## Red

**Teste criado:** test_taxa_com_km_excedente_acima_de_3km

**Motivo da falha:** a função devolvia sempre 5, então o teste falhou com assert 5 == 7

## Green

**Implementacao realizada:** adicionei um if para distância maior que 3 km, que calcula os km excedentes e soma R$ 2 por km à taxa base.

## Refactor

**Melhoria realizada:** troquei os números soltos (5, 3, 2 e 100) por constantes com nome, sem mudar o comportamento.

**Resultado final:** os 7 testes da suíte passam.
