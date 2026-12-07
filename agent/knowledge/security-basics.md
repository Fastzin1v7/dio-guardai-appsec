# Fundamentos de segurança

**Vulnerabilidade** é uma fraqueza; **ameaça** é uma fonte ou evento capaz de causar dano; **risco** combina o impacto dessa consequência com a probabilidade no contexto observado.

- **Confidencialidade:** informações acessíveis só a quem está autorizado.
- **Integridade:** dados corretos e protegidos de alterações indevidas.
- **Disponibilidade:** sistema e informação acessíveis quando necessários.

## Matriz didática

Atribua 1 (baixo), 2 (médio) ou 3 (alto) a cada dimensão. Para impacto, considere quais ativos e operações poderiam ser afetados. Para probabilidade, considere exposição, pré-requisitos e controles comprovados. Multiplique os valores: **1–2 baixa**, **3–4 média**, **6 alta**, **9 crítica**. Se uma dimensão não puder ser avaliada, indique “a confirmar” em vez de inventar uma nota. Informe a confiança separadamente.

## Boas práticas

Parametrize valores SQL, aplique autorização no servidor, reduza privilégios do banco, mantenha segredos fora do repositório, registre falhas sem coletar informações desnecessárias e proteja backups com testes de restauração. Para SQL Injection, use CWE-89 para classificar a falha. Use MITRE ATT&CK somente se houver evidência suficiente de um comportamento observável; a presença de uma fraqueza sozinha não comprova uma técnica.
