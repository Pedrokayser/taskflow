# Conflito do checkpoint 2

## O que entrou em conflito
A tabela de endpoints do README.md:

    <<<<<<< HEAD
    | GET | `/tasks?done=true` | Filtra tarefas por status |
    =======
    | GET | `/tasks/{id}` | Busca uma tarefa pelo id |
    >>>>>>> main

## Por que aconteceu
Fiz o trabalho sozinho. As branches feature/busca-id e feature/filtro-status saíram da mesma main e cada uma adicionou uma linha no mesmo ponto da tabela.

## Como resolvi
Mantive as duas linhas e removi os marcadores. Comandos: git merge main, git add README.md, git commit e git push. Depois os 7 testes passaram.

![PR com conflito](img/pr-conflito.png)
