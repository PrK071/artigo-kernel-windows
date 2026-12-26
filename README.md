# Processamento de Dados e Implicações de Segurança em Sistemas de Nível Kernel

**Uma Análise sob a Perspectiva da Ciência de Dados em Ambientes Windows**

Artigo científico formatado no padrão da **Revista DataPoint** (*eISSN 3086-433X*) — Curso Superior de Tecnologia em Ciência de Dados da **FATEC Baixada Santista – Rubens Lara (Centro Paula Souza)**.

## Autores
- **Luiz Gabriel de Andrade Souza** (`PrK071`) — FATEC Rubens Lara
- **Pedro Henrique Teixeira Alves** (`kyl8`) — FATEC Rubens Lara
- **Orientador:** Prof. Vagner dos Santos Macedo — FATEC Rubens Lara

## Estrutura do Repositório

```text
.
├── overleaf/
│   ├── main.tex                                     # Manuscrito completo em LaTeX (pdfLaTeX, toggle duplo-cego)
│   ├── referencias.bib                              # Base BibTeX com 32 referências verificadas
│   ├── fig1_arquitetura_ring0.png                   # Figura 1 (300 DPI) — Arquitetura Windows x64 e Ring 0
│   ├── fig2_pipeline_ciencia_dados.png              # Figura 2 (300 DPI) — Pipeline analítico de telemetria
│   └── Artigo_Overleaf_Pronto.zip                   # Pacote pronto para upload direto no Overleaf
├── docx/
│   ├── Artigo_Revista_DataPoint_Final_ComAutores.docx
│   ├── Artigo_Revista_DataPoint_Final_ComAutores.pdf
│   ├── Artigo_Revista_DataPoint_Submissao_DuploCego.docx  # Anonimizado (14 páginas) para submissão inicial
│   └── Artigo_Revista_DataPoint_Submissao_DuploCego.pdf
└── apresentacao/
    ├── Apresentacao_Artigo_Kernel_DataPoint_FATEC.pptx          # 12 slides (tema Revista DataPoint • eISSN 3086-433X)
    ├── Modelo_Reutilizavel_Revista_DataPoint_FATEC.pptx         # Template reutilizável Revista DataPoint (7 layouts)
    ├── Apresentacao_Artigo_Kernel_Revista_Conecta_FATEC.pptx    # 12 slides (tema Revista Conecta • ISSN 2675-004X)
    └── Modelo_Reutilizavel_Revista_Conecta_FATEC.pptx           # Template reutilizável Revista Conecta (7 layouts)
```

## Submissão à Revista DataPoint
- **Extensão:** 14 páginas (dentro da faixa exigida de 10 a 15 páginas com referências).
- **Revisão duplo-cega:** utilizar `docx/Artigo_Revista_DataPoint_Submissao_DuploCego.docx` na primeira submissão e informar os nomes completos + **ORCID iD** de todos os autores apenas nos metadados da plataforma OJS.
- **Overleaf:** para compilar a versão anonimizada no LaTeX, altere `\duplocegofalse` para `\duplocegotrue` no topo de `overleaf/main.tex`.
