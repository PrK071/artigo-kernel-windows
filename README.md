# Processamento de Dados e Implicações de Segurança em Sistemas de Nível Kernel

**Uma Análise sob a Perspectiva da Ciência de Dados em Ambientes Windows**

Artigo científico aprofundado desenvolvido no Curso Superior de Tecnologia em Ciência de Dados da **FATEC Baixada Santista – Rubens Lara (Centro Paula Souza)**, com edições prontas para **Revista Conecta** (*ISSN 2675-004X*, 12–25 páginas) e **Revista DataPoint** (*eISSN 3086-433X*, 10–15 páginas), além de apresentações completas e modelos reutilizáveis para ambos os periódicos.

## Autores
- **Luiz Gabriel de Andrade Souza** (`PrK071`) — FATEC Rubens Lara
- **Pedro Henrique Teixeira Alves** (`kyl8`) — FATEC Rubens Lara
- **Orientador:** Prof. Vagner dos Santos Macedo — FATEC Rubens Lara

## Destaques Técnicos e Científicos (Edição Aprofundada)
- **Internos do Windows x64:** despacho de `syscall` (`IA32_LSTAR` → `KiSystemCall64` → `KiServiceTable`), `_EPROCESS`/`ActiveProcessLinks` vs. `KPRCB`/`PspCidTable` (*cross-view detection*), árvores VAD (`_MMVAD`), *PatchGuard* (KPP), VBS/VTL~1 (*Secure Kernel* / HVCI $W \oplus X$ via SLAT/EPT) e remapeamento IOMMU/VT-d contra placas PCIe DMA (*Thunderclap*).
- **Forense e Engenharia Ofensiva:** DKOM, mapeamento manual via BYOVD (`kdmapper`/`iqvw64e.sys`, `mhyprot2.sys` `CVE-2020-36603`, catálogo `LOLDrivers` com 2.418 drivers), artefatos em `PiDDBCacheTable` e `MmUnloadedDrivers`, e *NMI Stack Walking*.
- **Ciência de Dados e Modelagem Matemática:** arquitetura de *ring buffers* do ETW vs. `ETW-Ti` (PPL/ELAM), Equação (1) do *Isolation Forest*, Equação (2) do Teorema de Bayes aplicada à falácia da taxa-base com curvas quantitativas (`Figura 3`), e comparativo empírico de 8 arquiteturas (*Ah-Fat/ETW-Ti*, *DeepLog*, *Unicorn*, *VACnet*, *NVIDIA Vision/IBP*, *AntiCheatPT_256*, *HAWK IEEE TIFS 2026*, *Synopticon* e *Tirith ACM CCS 2026*).
- **Base Bibliográfica:** 43 referências verificadas (IEEE S&P, IEEE TIFS, ACM CCS, ACM ARES, NDSS, USENIX Security, USENIX RAID, IEEE CoG, SBSeg/SBC, Microsoft Learn, CrowdStrike RCA, NVD/NIST, LGPD e GDPR).

## Estrutura do Repositório

```text
.
├── overleaf/
│   ├── main.tex                                              # Manuscrito aprofundado em LaTeX (43 refs, 2 equações, 3 figuras, 4 quadros)
│   ├── referencias.bib                                       # Base BibTeX completa das 43 fontes verificadas
│   ├── fig1_arquitetura_ring0.png                            # Figura 1 (300 DPI) — Arquitetura Windows x64, Ring 0 e VBS
│   ├── fig2_pipeline_ciencia_dados.png                       # Figura 2 (300 DPI) — Pipeline analítico de telemetria
│   ├── fig3_falacia_taxa_base.png                            # Figura 3 (300 DPI) — Curvas bayesianas da falácia da taxa-base
│   └── Artigo_Overleaf_Pronto.zip                            # Pacote completo pronto para upload direto no Overleaf
├── docx/
│   ├── Artigo_Completo_Aprofundado_ComAutores.docx / .pdf    # Edição completa aprofundada (padrão Revista Conecta: 12–25 págs.)
│   ├── Artigo_Completo_Aprofundado_DuploCego.docx / .pdf     # Edição aprofundada anonimizada para revisão duplo-cega
│   ├── Artigo_Revista_DataPoint_Final_ComAutores.docx / .pdf # Edição compacta (14 págs., norma estrita DataPoint: 10–15 págs.)
│   └── Artigo_Revista_DataPoint_Submissao_DuploCego.docx/.pdf# Edição DataPoint anonimizada (14 págs.)
└── apresentacao/
    ├── Apresentacao_Artigo_Kernel_DataPoint_FATEC.pptx       # 12 slides prontos (tema Revista DataPoint • eISSN 3086-433X)
    ├── Modelo_Reutilizavel_Revista_DataPoint_FATEC.pptx      # Template reutilizável Revista DataPoint (7 layouts)
    ├── Apresentacao_Artigo_Kernel_Revista_Conecta_FATEC.pptx # 12 slides prontos (tema Revista Conecta • ISSN 2675-004X)
    └── Modelo_Reutilizavel_Revista_Conecta_FATEC.pptx        # Template reutilizável Revista Conecta (7 layouts)
```
