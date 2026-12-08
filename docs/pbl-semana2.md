# Situação-problema: PagaFácil

## 1. Correção de segurança hoje (comandos)

    git switch main
    git pull
    git switch -c hotfix/login
    git commit -am "fix: corrige falha de segurança no login"
    git push -u origin hotfix/login
    # abrir PR para a main, revisar, fazer merge e deploy
    git switch develop
    git cherry-pick HASH_DA_CORRECAO

## 2. Problemas do processo atual
| Problema | Ligação com a aula |
| --- | --- |
| Features duram de 2 a 4 semanas | Branches longas geram conflitos |
| Uma release por mês | Lote grande aumenta o risco |
| Uma semana de testes manuais | Feedback lento, sem testes automáticos |

## 3. Estratégia recomendada e justificativa
GitHub Flow: branches curtas, Pull Request com revisão e main sempre pronta para deploy. As correções chegam à produção em horas, com um fluxo mais simples que o GitFlow.

## 4. O que precisa existir antes de mudar
Testes automáticos, integração contínua, revisão por Pull Request, proteção da main e um deploy automatizado.
