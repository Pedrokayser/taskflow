# Situação-problema: ShopRápido

## 1. Diagnóstico
| Problemas de ambiente | Problemas de deploy |
| --- | --- |
| A versão de uma biblioteca no servidor era diferente da usada pelo dev | O site ficava 15 minutos fora do ar a cada deploy |
| O ambiente de produção era configurado à mão, sem registro | Voltar à versão antiga foi manual e levou 2 horas |
| Não havia como garantir que o testado era o que rodava | A correção foi publicada na véspera da Black Friday, sem proteção |

## 2. Estratégia escolhida
Rolling update, com a aplicação em containers no Kubernetes.

Justificativa: a troca é feita aos poucos (uma réplica por vez) e a readinessProbe só envia tráfego a quem está saudável, então a indisponibilidade é zero. Se a versão nova tiver bug, só uma parte pequena das réplicas é afetada e as antigas continuam no ar. O custo é baixo, pois não é preciso manter um segundo ambiente completo como no blue-green, e é mais simples de operar que o canary.

## 3. Rollback em menos de 1 minuto
O Deployment guarda o histórico de revisões. Basta rodar kubectl rollout undo deployment/taskflow: o Kubernetes volta para a imagem anterior, também aos poucos, e acompanha com kubectl rollout status. Como a imagem antiga está versionada no registry (por exemplo taskflow:v0.3), o ambiente volta idêntico ao que já funcionava.

## 4. Simulação
No laboratório, apontei o Deployment para uma imagem inexistente (v9.9). O Pod novo ficou em ErrImagePull, mas os 3 Pods antigos seguiram em Running e a API não saiu do ar. Depois o rollout undo restaurou a versão anterior.

![Pod com erro](img/k8s-erro.png)

![Rollback](img/k8s-undo.png)
