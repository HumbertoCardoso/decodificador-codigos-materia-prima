# Decodificador de códigos de matéria-prima

Ferramenta demonstrativa para transformar um código de matéria-prima em informação legível para orçamento: material, cor/carga, espessura e dimensões.

## Problema
Em orçamento industrial, código de fornecedor costuma vir compacto e difícil de ler. Conferir manualmente toma tempo e abre espaço para erro de material ou medida.

## Solução
- Recebe o código digitado ou colado de uma lista
- Separa material, cor/carga, espessura e dimensões
- Identifica forma do item: chapa, tarugo ou tubo
- Devolve o resultado em tabela pronta para conferir e copiar

## Exemplo fictício
| Código | Material | Forma | Espessura | Dimensões |
|---|---|---|---|---|
| EX-PEAD-NAT-10-1000x2000 | PEAD natural | Chapa | 10 mm | 1000 x 2000 mm |

## Tecnologias
Google Sheets · Python · regras de negócio industriais · IA aplicada

## Observação
Projeto demonstrativo com dados fictícios. Nenhum dado real de empresa, cliente ou fornecedor é publicado neste repositório.
