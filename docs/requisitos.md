# Levantamento de Requisitos – Sistema de Rede de Cinemas

## Requisitos Funcionais

| Código | Descrição |
|--------|-----------|
| RF01 | O sistema deve permitir o cadastro de unidades de cinema com nome, cidade, estado, bairro e número de salas disponíveis. |
| RF02 | O sistema deve permitir o cadastro de filmes com título, duração, classificação etária, gênero e sinopse. |
| RF03 | O sistema deve permitir o cadastro de sessões, vinculando um filme a uma unidade de cinema com data, horário e sala definidos. |
| RF04 | O sistema deve permitir o registro da quantidade de ingressos vendidos por sessão. |
| RF05 | O sistema deve exibir o total de ingressos vendidos por sessão. |
| RF06 | O sistema deve exibir o total de ingressos vendidos por unidade de cinema. |
| RF07 | O sistema deve exibir o total de ingressos vendidos por filme. |
| RF08 | O sistema deve listar todas as sessões ativas de uma determinada unidade de cinema. |
| RF09 | O sistema deve permitir a consulta de filmes por gênero. |

## Regras de Negócio

| Código | Descrição |
|--------|-----------|
| RN01 | Cada sessão deve estar vinculada a exatamente uma unidade de cinema e um filme. |
| RN02 | A quantidade de ingressos vendidos em uma sessão não pode ser negativa. |
| RN03 | A duração do filme deve ser informada em minutos e deve ser maior que zero. |
| RN04 | A classificação etária deve ser um dos valores válidos: Livre, 10, 12, 14, 16 ou 18 anos. |
| RN05 | O número de salas de uma unidade deve ser maior que zero. |
| RN06 | Não é permitido cadastrar duas sessões com o mesmo filme, sala e horário na mesma unidade. |
| RN07 | A data da sessão deve ser uma data válida no formato dd/mm/aaaa. |

## Atores do Sistema

- **Funcionário/Administrador:** responsável por cadastrar unidades, filmes e sessões, além de registrar e consultar a venda de ingressos.
- **Espectador:** consulta os filmes em cartaz, horários e classificação etária das sessões disponíveis.
