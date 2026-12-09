# Situação-problema: EduTech Saber

## 1. Diagnóstico
| Problema | Prática de CI que resolve |
| --- | --- |
| Build feito no notebook do tech lead | Build automático em um servidor limpo |
| Não existem testes automatizados | Testes que se verificam, com resultado verde ou vermelho |
| Deploy só uma vez por semana, na sexta | Integração frequente, com mudanças pequenas |
| O bug passou pela revisão de código | Revisão automática junto da revisão humana |

## 2. Pipeline proposto
1. Baixar o código: o pipeline parte sempre do repositório.
2. Instalar dependências: ambiente limpo e reprodutível.
3. Lint: é a etapa mais barata e falha cedo.
4. Testes com cobertura: confirmam que a regra de negócio funciona.
5. Merge só com tudo verde: o check fica obrigatório na main.

## 3. Teste que pegaria o bug da nota decimal

    def test_nota_final_com_decimal():
        assert nota_final(7.5, 8.5) == 8.0

## 4. Plano de adoção
Começar pelos bugs que já aconteceram: para cada falha reportada pelo suporte, escrever um teste que a reproduz. Depois ligar um pipeline simples (lint e testes) a cada PR, sem parar as entregas, e só então tornar o check obrigatório.
