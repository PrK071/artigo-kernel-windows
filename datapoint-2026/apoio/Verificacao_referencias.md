# Conferência das referências da versão DataPoint

**Processamento de Dados e Implicações de Segurança em Sistemas de Nível Kernel**

27 de dezembro de 2026 · Material de apoio aos autores

Localizei as **27 fontes** da bibliografia do manuscrito de 15 páginas. São sete trabalhos científicos, dois textos legais e 18 documentos técnicos ou institucionais. Os cinco DOI conferem com os registros da Crossref. A USENIX publica as fichas dos outros dois trabalhos científicos. Todas as referências têm chamada no artigo.

## Correções feitas nos três formatos

- A Riot Games publicou o texto sobre o Vanguard. O autor identificado na página é Phillip Koskinas. Atualizei a autoria e o título para *Incoming: Vanguard On-Demand*, a ordem alfabética, a citação na seção 4.3 e a fonte do Quadro 1.
- Completei a identificação da [primeira edição do PRISM](https://www.ndss-symposium.org/ndss2027/submissions/cfp-prism/) e a paginação de Liu et al. (p. 1–12) e Monzani et al. (p. 1–19). A paginação corresponde à dos artigos em PDF publicados pelo evento.

## Onde conferir cada afirmação

A primeira coluna com links leva à fonte citada no manuscrito. Para os trabalhos com DOI, o link adicional abre o registro da Crossref. Os números das seções remetem à versão DataPoint. A ordem é a mesma da bibliografia corrigida.

| Nº | Fonte | Seção do artigo | Evidência e limites |
|---:|---|---|---|
| 1 | [Ah-Fat et al. (2020)](https://www.usenix.org/conference/raid2020/presentation/ah-fat) | 2.3, 3.2 e 4.1 | RAID 2020, p. 181–194. A [Figura 5, p. 189](https://www.usenix.org/system/files/raid20-ah-fat.pdf#page=9), informa as detecções por grupo. O experimento 4 trata dos eventos benignos. |
| 2 | [Axelsson (2000)](https://people.scs.carleton.ca/~soma/id-2007w/readings/axelsson-base-rate.pdf) | 4.1 | ACM TISSEC, v. 3, n. 3, p. 186–205. Fundamenta o efeito da taxa-base. O exemplo de 100 mil sessões foi construído para o manuscrito. [DOI 10.1145/357830.357849](https://api.crossref.org/works/10.1145/357830.357849). |
| 3 | [Brasil (2018)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) | 4.5 | Lei nº 13.709/2018, texto compilado. Art. 6º, incisos I, III e VI, e art. 20, sobre revisão de decisões automatizadas nas condições previstas em lei. |
| 4 | [CrowdStrike (2024)](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf) | 4.4 e Quadro 2 | Relatório do Channel File 291, p. 2–3. O modelo previa 21 entradas e o sensor fornecia 20. A estimativa de dispositivos afetados vem da fonte 26. |
| 5 | [Dorner e Klausner (2024)](https://arxiv.org/abs/2408.00500) | 4.3 e Quadro 1 | ARES 2024, p. 1–11. A seção 4.2 da versão aberta descreve o Easy Anti-Cheat. A comparação abrange quatro produtos nas versões avaliadas. [DOI 10.1145/3664476.3670433](https://api.crossref.org/works/10.1145/3664476.3670433). |
| 6 | [ESET (2024)](https://support.eset.com/en/ca8612-eset-customer-advisory-link-following-local-privilege-escalation-vulnerability-in-eset-products-for-windows-fixed) | 4.4 e Quadro 2 | Comunicado 2024-0003, de 14 de fevereiro. A CVE-2024-0353 pressupunha a possibilidade de executar código local com poucos privilégios. |
| 7 | [Koskinas (2026)](https://www.riotgames.com/en/news/vanguard-on-demand) | 4.3 e Quadro 1 | Riot Games, 24 de junho. A seção “Vanguard Pre-Check” descreve as condições para o modo sob demanda. Trata-se do anúncio do fornecedor. |
| 8 | [Liu et al. (2026)](https://www.ndss-symposium.org/wp-content/uploads/prism2026-12.pdf) | 2.3, 3.2, 4.2 e Tabela 1 | PRISM 2026, [Tabela III, p. 8](https://www.ndss-symposium.org/wp-content/uploads/prism2026-12.pdf#page=8). Conferidas as contagens de arestas das colunas “Control” e “All Techniques” em cinco dispositivos Windows. [DOI 10.14722/prism.2026.23012](https://api.crossref.org/works/10.14722/prism.2026.23012). |
| 9 | [Matheus et al. (2024)](https://www.inf.ufpr.br/vinicius/files/SBSeg-2024-3.pdf) | 1, 4.3, 4.5 e Quadro 1 | SBSeg 2024, p. 477–491, seções 5.1 e 5.2. Registros locais de BattlEye e Vanguard e tráfego cifrado. A observação do tráfego não identifica o conteúdo transmitido. [DOI 10.5753/sbseg.2024.241475](https://api.crossref.org/works/10.5753/sbseg.2024.241475). |
| 10 | [Microsoft (2017)](https://learn.microsoft.com/en-us/security-updates/securityadvisories/2017/4022344) | 1, 4.4 e Quadro 2 | Comunicado 4022344, revisto em 12 de maio. A CVE-2017-0290 permitia execução como LocalSystem durante a inspeção de arquivos. A fonte não demonstra execução em anel 0. |
| 11 | [Microsoft (2021)](https://learn.microsoft.com/en-us/windows-hardware/drivers/ifs/completing-an-i-o-operation-in-a-preoperation-callback-routine) | 2.2 e Figura 1 | Documentação de minifiltros. A rotina de pré-operação pode concluir um pedido de entrada e saída antes de encaminhá-lo. |
| 12 | [Microsoft (2022a)](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/wdm/ns-wdm-_ob_pre_create_handle_information) | 2.2 | Estrutura OB_PRE_CREATE_HANDLE_INFORMATION. Os campos DesiredAccess e OriginalDesiredAccess distinguem os direitos pedidos dos que podem ser concedidos. |
| 13 | [Microsoft (2022b)](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/wdm/nf-wdm-obregistercallbacks) | 2.2 | Função ObRegisterCallbacks. Registro das rotinas que acompanham operações com identificadores de objetos, inclusive processos. |
| 14 | [Microsoft (2023)](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ntddk/ns-ntddk-_ps_create_notify_info) | 2.2 | Estrutura PS_CREATE_NOTIFY_INFO. Os campos ParentProcessId, CommandLine e CreationStatus permitem contextualizar ou impedir a criação do processo. |
| 15 | [Microsoft (2025a)](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/driver-x64-restrictions) | 2.1 | Driver x64 restrictions. Restrições a alterações de código e estruturas protegidas do núcleo. |
| 16 | [Microsoft (2025b)](https://learn.microsoft.com/en-us/windows/win32/procthread/process-handles-and-identifiers) | 2.3 | Process handles and identifiers. O identificador de processo tem validade limitada à vida do processo. |
| 17 | [Microsoft (2025c)](https://learn.microsoft.com/en-us/windows-hardware/drivers/gettingstarted/user-mode-and-kernel-mode) | 2.1 | User mode and kernel mode. Isolamento dos processos em modo usuário e compartilhamento do espaço de endereçamento do núcleo. |
| 18 | [Microsoft (2025d)](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/oem-vbs) | 2.1 | Virtualization-based security. Uso do hipervisor para isolamento e integridade de código protegida por virtualização. |
| 19 | [Microsoft (2026a)](https://learn.microsoft.com/en-us/windows/win32/etw/about-event-tracing) | 2.2 e Figura 1 | About event tracing. Funções de controladores, provedores e consumidores do ETW e estatísticas de perda de eventos. |
| 20 | [Microsoft (2026b)](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/microsoft-recommended-driver-block-rules) | 2.1 e 4.4 | Microsoft recommended driver block rules. Escopo da lista de bloqueio de drivers vulneráveis e possíveis impactos na compatibilidade. |
| 21 | [Microsoft (2026c)](https://learn.microsoft.com/en-us/windows/win32/wesp/wesp-api-overview) | 4.5 | Visão geral da API da WESP. A página identifica a API como prévia e descreve o driver compartilhado. O anúncio da plataforma consta da fonte 24. |
| 22 | [Monzani et al. (2026)](https://www.ndss-symposium.org/ndss-paper/unveiling-byovd-threats-malwares-use-and-abuse-of-kernel-drivers/) | 2.1 e 4.4 | NDSS 2026, [resumo, p. 1](https://www.ndss-symposium.org/wp-content/uploads/2026-s1491-paper.pdf). Foram examinadas 8.779 amostras e 773 drivers assinados distintos. Houve 48 sinalizações e sete drivers com vulnerabilidades até então desconhecidas. [DOI 10.14722/ndss.2026.231491](https://api.crossref.org/works/10.14722/ndss.2026.231491). |
| 23 | [Soliven e Kimura (2022)](https://www.trendmicro.com/en_us/research/22/h/ransomware-actor-abuses-genshin-impact-anti-cheat-driver-to-kill-antivirus.html) | 4.4 e Quadro 2 | Trend Micro, 24 de agosto. Relato de abuso do driver mhyprot2.sys em um ambiente já comprometido. A vítima não precisava ter o jogo instalado. |
| 24 | [Sullivan (2026)](https://techcommunity.microsoft.com/blog/windows-itpro-blog/whats-next-windows-endpoint-security-platform-and-driver-quality/4572663) | 4.5 | Windows IT Pro Blog, 17 de novembro. Anúncio da disponibilidade geral da plataforma WESP no Windows 11. |
| 25 | [União Europeia (2016)](https://eur-lex.europa.eu/legal-content/PT/TXT/?uri=CELEX:32016R0679) | 4.5 | Regulamento (UE) 2016/679, JO L 119, p. 1–88, art. 5º, nº 1, alínea c. O princípio citado é o da minimização dos dados. |
| 26 | [Weston (2024)](https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/) | 4.4 | Microsoft, 20 de julho. A cifra de 8,5 milhões de dispositivos Windows atingidos pela falha da CrowdStrike é uma estimativa da empresa. |
| 27 | [Zhang, Sun e Qian (2026)](https://www.usenix.org/conference/usenixsecurity26/presentation/zhang-jiayi) | 4.5 | USENIX Security 2026, p. 7075–7094. O XGuardian analisa trajetórias de mira a partir de duas medidas angulares no servidor. |

## Reanálise dos dados

- **Detecção** — Os três grupos da Figura 5 de Ah-Fat et al. somam 118 + 120 + 11 = 249 detecções em 125 + 125 + 11 = 261 casos positivos. A sensibilidade conjunta é de **95,40%**. Os 230 alertas em aproximadamente 80 milhões de eventos benignos pertencem a outro experimento e não permitem calcular a precisão em conjunto com a Figura 5.
- **Filtragem** — Na Tabela III de Liu et al., as linhas dc, h1, h2, h3 e h4 somam 89.551 arestas antes da filtragem e 3.196 depois dela. A redução agregada foi de **96,43%**. A linha fs corresponde ao controle Linux e ficou fora do cálculo. A redução mede o tamanho do grafo, sem indicar quantos ataques foram detectados ou quantas evidências se perderam.

As contas podem ser reproduzidas com [reanalise.py](reanalise.py). Os valores por dispositivo estão em [tabela1.csv](tabela1.csv).

## Limites da conferência

O acesso automatizado direto ao EUR-Lex exigiu JavaScript. A identificação e o conteúdo do regulamento foram conferidos pelo código CELEX 32016R0679 e pelo [texto oficial indexado em português](https://eur-lex.europa.eu/legal-content/EN-PT/ALL/?uri=CELEX%3A32016R0679). A publicação de Weston foi confirmada no blog oficial da Microsoft após falha local de resolução do endereço.

O relatório cobre a bibliografia da versão DataPoint. A documentação dos fabricantes registra o que cada um declara sobre seus produtos. Não foram realizados testes independentes das versões atuais dos programas nem replicados os experimentos originais.
