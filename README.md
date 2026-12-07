# GuardAI | Mentor AppSec defensivo para o DIO Agent

Especialização em português do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para revisar código e configuração, explicar riscos e orientar correções verificáveis. A melhoria é um **parecer padronizado**, com impacto, probabilidade, severidade, confiança e uma forma segura de validar cada correção. Não há treinamento de modelo. Este repositório contém a extensão original e não redistribui os arquivos do projeto-base.

## O que tem aqui

- [AGENTS.md](AGENTS.md): roteamento e tabela de skills para usar este repositório diretamente.
- [agent/persona.md](agent/persona.md): postura do mentor e prioridades.
- [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md): conceitos e matriz de risco.
- [Skills de AppSec](skills/vulnerability-analysis/README.md): documentação e instruções do agente.
- [Caso de estudo](examples/README.md): revisão documental de uma consulta montada por concatenação e exemplo **corrigido**, com teste de consulta parametrizada. O exemplo é uma busca de usuário, não um sistema completo de login.

## Como usar

1. Instale e configure o [Hermes](https://hermes-agent.nousresearch.com/docs) seguindo a documentação oficial.
2. Clone este repositório e abra o terminal dentro de `dio-guardai-appsec`, onde está o `AGENTS.md`.
3. Inicie o agente no terminal com `hermes`. Dê somente acesso aos arquivos necessários, sem autorizar comandos ou rede para a revisão.
4. Diga: “Revise a busca de usuários em examples/app.py. Antes de sugerir algo, confirme o objetivo e o contexto. Classifique impacto e probabilidade e proponha uma validação local.”
5. Se estiver usando a cópia do DIO Agent original, copie a pasta da skill e o arquivo de conhecimento para os mesmos caminhos da base. Acrescente a linha de **Revisão AppSec** à tabela do `AGENTS.md` existente e incorpore a seção **Postura AppSec** à persona existente. Não substitua as outras skills ou a persona inteira.

## Evidências e limites

~~~sh
python -m unittest discover -s examples -v
~~~

Os testes exercitam uma base SQLite em memória, sem rede: busca conhecida, nome com apóstrofo, usuário ausente e valores tratados literalmente. A execução real do Hermes não faz parte dos testes; os [cenários de conversa](examples/README.md#cenários-de-conversa) são um roteiro de validação manual, não uma transcrição.

## Fontes

- [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [OWASP: prevenção de SQL Injection](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [MITRE CWE-89: SQL Injection](https://cwe.mitre.org/data/definitions/89.html)
