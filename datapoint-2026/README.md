# Edição revisada para a Revista DataPoint

Esta edição de *Processamento de Dados e Implicações de Segurança em Sistemas de Nível Kernel* foi preparada em 27 de dezembro de 2026. O artigo investiga como as decisões de coleta, análise e resposta afetam a segurança e a privacidade de quem usa o Windows.

[Leia em PDF](Artigo_DataPoint.pdf) · [Edite em DOCX](Artigo_DataPoint.docx) · [Abra em RTF](Artigo_DataPoint.rtf)

## O que mudou

- A fundamentação acompanha a criação de um processo e a abertura de um arquivo para explicar onde a proteção observa dados e onde ela pode interromper uma operação. O texto também diferencia os privilégios de um serviço dos privilégios de um driver.
- A discussão sobre Vanguard, Easy Anti-Cheat e BattlEye indica quais comportamentos foram observados em estudos e quais foram descritos pelos fabricantes. Inclui o modo sob demanda do Vanguard em computadores elegíveis.
- Os casos da Microsoft, da ESET, do Genshin Impact e da CrowdStrike ilustram caminhos distintos. Cada um traz as condições que levaram ao problema e o que a falha pode causar ao usuário.
- A análise de Ciência de Dados explica como a escolha de variáveis e denominadores influencia os resultados. A discussão aborda falsos alertas, filtragem de telemetria e a evidência que pode se perder quando uma relação é removida do grafo.
- A versão tem 27 referências conferidas. O [relatório de verificação](apoio/Verificacao_referencias.md) reúne os links, as páginas e as seções consultadas.

## Como conferir os cálculos

O estudo de Ah-Fat e colaboradores registrou 249 detecções em 261 casos positivos. Os alertas sobre eventos benignos foram medidos em outro experimento. [Figura 5, p. 189](https://www.usenix.org/system/files/raid20-ah-fat.pdf#page=9)

Na reanálise de Liu e colaboradores, a filtragem reduziu de 89.551 para 3.196 o total de relações nos grafos de cinco dispositivos Windows. A redução de 96,43% mede o tamanho dos grafos após a filtragem. [Tabela III, p. 8](https://www.ndss-symposium.org/wp-content/uploads/prism2026-12.pdf#page=8)

Para reproduzir os cálculos, execute na raiz do repositório com Python 3.

```sh
python datapoint-2026/apoio/reanalise.py
```

O script recria a [tabela de dados](apoio/tabela1.csv) e usa apenas a biblioteca padrão. Os dados são agregados e vêm dos estudos publicados. O cenário de 100 mil sessões no artigo é um exemplo didático.

## Preparação para avaliação

O DOCX é a cópia editável preparada para avaliação duplo-cega. O PDF serve para conferência e o RTF oferece outra opção de edição. A edição tem 15 páginas no Word e segue o modelo de submissão da revista, com citações e referências em ABNT e tabela numérica conforme as normas do IBGE. [Diretrizes da DataPoint](https://www.fatecrl.edu.br/revista/datapoint/index.php/dp/about/submissions) · [Modelo da revista](https://www.fatecrl.edu.br/revista/datapoint/index.php/dp/libraryFiles/downloadPublic/1) · [Normas do IBGE](https://biblioteca.ibge.gov.br/visualizacao/livros/liv23907.pdf)

Antes de enviar o manuscrito, confira a paginação e as propriedades do arquivo salvo. Confirme o cronograma, as condições de autoria, os cadastros por ORCID e as declarações solicitadas pela revista. Informe nos comentários ao editor que o trabalho tem versões públicas neste repositório. [Cronograma da revista](https://www.fatecrl.edu.br/revista/datapoint/index.php/dp/cronograma)
