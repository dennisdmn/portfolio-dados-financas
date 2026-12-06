# Progresso

Etapa atual: 1 concluída. Etapa 2 aguarda "pode iniciar" do Dennis.

| Etapa | Entrega | Status |
|---|---|---|
| 0 | Planejamento e decisões (ver `memory.md`) | Concluída |
| 1 | Modelo de dados: dimensões, fatos, PK e FK (`docs/modelo_dados.md`) | Concluída (v0.1 aprovada) |
| 2 | Excel v1: cadastros, plano de contas, premissas | Aguardando "pode iniciar" |
| 3 | Gerador Python: dimensões e fatos | Pendente |
| 4 | Excel: orçamento, DRE, DFC, BP, dívida, CAPEX, IFRS 16 | Pendente |
| 5 | Databricks: bronze, silver e gold | Pendente |
| 6 | Power BI: modelo, DAX, drill-through | Pendente |
| 7 | GitHub e publicação | Pendente |

Critério de pronto de cada etapa: ver `agents.md`.

## Pendências
- GitHub: `.gitignore` (o upload pela web recusa arquivo oculto; enviar via git).
- GitHub: tag `etapa-1-v0.1` não aplicada.
- GitHub: pastas vazias (inputs, outputs, excel, data, databricks, powerbi) entram com o primeiro arquivo.
- `memory.md`: definir o caminho do clone local (P04). P01–P03 confirmadas em 2026-12-06.

## Log
- 2026-12-05: planejamento fechado; estrutura local criada; esquema das tabelas apresentado para aprovação.
- 2026-12-05: `docs/modelo_dados.md` v0.1 gravado, com ZJD (justificativas de desvios) e limites de materialidade em ZPR. Pendentes: proxy de produto (CTD/CTH) e regra de ZJD_QUALIDADE. GitHub só após OK da pasta local.
- 2026-12-05: modelo de dados v0.1 sem pendências (D23–D27: segmento/região, ZHC, proxy CTD/CTH, ZJD_QUALIDADE, nomes de campos). Aguardando OK final da pasta local para criar o GitHub.
- 2026-12-05: repositório `dennisdmn/portfolio-dados-financas` criado e publicado em 3 commits pela interface web (git push deu 403 na sessão da instalação; nova conversa deve funcionar). Pendentes: `.gitignore`, tag `etapa-1-v0.1`, pastas vazias. Próximo: Etapa 2 (Excel v1) só com "pode iniciar".
- 2026-12-06: revisão do `agents.md` (rotina de início, gatilho "pode iniciar", precedência, critério de pronto por etapa, exceções de constantes, dialeto SQL, níveis de Python, briefing e checklist do revisor, controle entre camadas); `memory.md` com premissas P01–P04; status da Etapa 1 corrigido.
