# TaskFlow

![CI](https://github.com/Pedrokayser/taskflow/actions/workflows/ci.yml/badge.svg)

API REST de tarefas em Python (FastAPI). Projeto-base da disciplina **DevOps Tools** (ADS · UNIPAR · 2026).

Neste projeto aplico práticas de DevOps, como versionamento com Git, testes automatizados, integração contínua e entrega contínua.

> Este repositório começa **sem nenhuma automação**. A cada semana, sua dupla adiciona uma camada DevOps:
> versionamento → colaboração → CI → containers e deploy → infraestrutura como código → monitoramento.

## Endpoints

| Método | Rota | O que faz |
| --- | --- | --- |
| GET | `/tasks` | Lista todas as tarefas |
| GET | `/tasks?done=true` | Filtra tarefas por status |
| GET | `/tasks/{id}` | Busca uma tarefa pelo id |
| POST | `/tasks` | Cria uma tarefa (`{"title": "...", "done": false}`) |
| PUT | `/tasks/{id}` | Atualiza uma tarefa |
| DELETE | `/tasks/{id}` | Remove uma tarefa |

Os dados ficam em memória: reiniciou a API, as tarefas somem.

## Como rodar

Requisito: Python 3.12 ou mais recente.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abra <http://127.0.0.1:8000/docs> para testar os endpoints pelo navegador.

## Como testar

```bash
pytest
```

## Estrutura

```
app/main.py          # a API
tests/test_tasks.py  # 3 testes automatizados
requirements.txt     # dependências com versões fixas
```

---

## Checkpoint 1 (tag `v0.1`): o que sua dupla deve fazer

- [ ] Fazer **fork** deste repositório e adicionar o colega como *collaborator*
- [ ] Criar um `.gitignore` para Python (inclua `.venv/` e `__pycache__/`)
- [ ] Fazer **pelo menos 5 commits** no padrão [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/), dos dois integrantes
- [ ] Substituir a seção "Integrantes" abaixo e completar este README
- [ ] Adicionar o print do `git log --graph --oneline` do laboratório
- [ ] Criar `docs/pbl-semana1.md` com a situação-problema EntregaJá
- [ ] Criar a tag: `git tag v0.1` e `git push --tags`

## Integrantes

- Pedro (@Pedrokayser)

## Histórico do Git

![git log --graph --oneline](docs/git-log.png)

## Pull Requests

- [#2 Template de PR](https://github.com/Pedrokayser/taskflow/pull/2)
- [#3 Busca por id](https://github.com/Pedrokayser/taskflow/pull/3)
- [#4 Filtro por status](https://github.com/Pedrokayser/taskflow/pull/4)

## Integração contínua

Todo push e todo PR para a main rodam o workflow `.github/workflows/ci.yml`: lint com ruff e testes com cobertura mínima de 70%. O check `testes` é obrigatório para fazer merge na main.

### PR bloqueado por teste quebrado
![PR bloqueado](docs/img/ci-bloqueado.png)
![Log do erro](docs/img/ci-log.png)

### Depois da correção
![CI verde](docs/img/ci-verde.png)

### GitHub Actions × Jenkins

| Critério | GitHub Actions | Jenkins |
| --- | --- | --- |
| Tempo de configuração | Um arquivo YAML no próprio repositório (usado neste projeto) | Segundo a aula: instalar o servidor, plugins e criar o job (laboratório não executado por mim) |
| Onde roda | Runners do GitHub, sem servidor próprio | Servidor próprio (self-hosted) |
| Quem mantém | O GitHub | Quem instala: atualizações e segurança ficam com a equipe |
| Legibilidade | YAML em .github/workflows/ci.yml | Jenkinsfile em Groovy |

## Como rodar com Docker

    docker build -t taskflow .
    docker run -d -p 8000:8000 taskflow

Acesse http://localhost:8000/docs

Imagem publicada a cada versão: `ghcr.io/pedrokayser/taskflow:v0.4`

## Kubernetes

Manifestos em `k8s/`: Deployment com 3 réplicas, rolling update sem indisponibilidade e readinessProbe, e Service NodePort.

    kubectl apply -f k8s/
    kubectl get pods

### 3 Pods rodando
![Pods](docs/img/k8s-pods.png)

### Versão quebrada: o Pod novo não sobe, os antigos seguem no ar
![Pod com erro](docs/img/k8s-erro.png)

### Rollback
![Rollback](docs/img/k8s-undo.png)

Troquei a imagem por uma versão que não existe (v9.9). O Pod novo ficou em ErrImagePull, mas os 3 Pods antigos continuaram Running, então a API não saiu do ar. O `kubectl rollout undo` voltou o Deployment à versão anterior.
