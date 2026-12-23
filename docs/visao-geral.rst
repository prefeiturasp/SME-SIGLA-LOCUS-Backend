Visão geral
===========

O que é este módulo?
--------------------

O **Módulo Locus** é o microserviço responsável pelo cadastro, consulta e acompanhamento funcional dos **servidores** da SME (Secretaria Municipal de Educação de São Paulo), separando os registros entre **servidores ativos** e **servidores em vacância (vacanciados)**.

Em termos simples: o Locus centraliza as informações funcionais do servidor — identificação, cargo base, atividade, unidade de lotação e de exercício, readaptação funcional, dados do concurso e encerramento de vínculo — para consulta, gestão e integração com os demais módulos do SIGLA.

Para que serve?
---------------

O sistema permite que a equipe da SME:

- **Cadastre e consulte servidores ativos** (RF, CPF, cargo atual, situação funcional, atividade, lotação e exercício)
- **Cadastre e consulte servidores vacanciados** (com data de encerramento do vínculo no cargo base)
- **Filtre e pesquise servidores** por múltiplos critérios (nome, RF, CPF, cargo, código EOL, DRE, atividade, situação funcional, liminar, remoção, entre outros)
- **Registre o histórico de atualizações** de cada servidor (motivo, data do documento e documento/referência)
- **Registre o histórico de alteração de status** (vacância e reativação)
- **Reative servidores vacanciados** pelo registro funcional
- **Acompanhe alterações com auditoria automática** (quem alterou, quando e quais campos mudaram)
- **Exponha uma API padronizada** para consumo pelo BFF e pelo frontend SIGLA

Onde ele se encaixa no ecossistema SIGLA?
-----------------------------------------

Este módulo integra o ecossistema de microserviços do SIGLA:

.. list-table:: Integrações do ecossistema
   :header-rows: 1
   :widths: 30 70

   * - Sistema
     - Papel no ecossistema Locus
   * - **BFF SIGLA**
     - Roteia e agrega as chamadas do frontend para os endpoints do Locus
   * - **Frontend SIGLA**
     - Interface usada pela equipe para consulta, filtro e edição cadastral
   * - **Módulo Usuários / Autenticação**
     - Emite os tokens JWT utilizados na autenticação das requisições
   * - **Demais módulos SIGLA**
     - Podem consultar dados de servidores ativos e vacanciados via API

Exemplo prático do dia a dia
----------------------------

Imagine o seguinte cenário:

1. Um servidor ingressa no cargo base após convocação, escolha de vaga e nomeação.
2. Seu cadastro fica disponível em **Servidores ativos**, com dados funcionais, atividade (ex.: *Regência*), unidade de lotação e unidade de exercício (código EOL e DRE).
3. Caso passe por readaptação funcional, são registrados o **tipo de laudo** e a **atividade de readaptação**.
4. Em alterações relevantes (ex.: mudança de lotação), a equipe registra um **histórico de atualização** com motivo, data e documento.
5. A equipe pode filtrar a listagem por DRE, código EOL, cargo, situação funcional ou buscar diretamente por nome, RF ou CPF.
6. Quando o vínculo no cargo base é encerrado (PATCH com ``data_encerramento_vinculo``), o registro passa a constar em **Servidores vacanciados** e é gravado um histórico de status ``VACANCIADO``.
7. Para reativar, a equipe chama ``POST /servidores/{rf}/reativar/``: o status volta a ``ATIVO``, a data de encerramento é limpa e é gravado um histórico de status ``ATIVO``.

Fluxo resumido
--------------

.. code-block:: text

   Frontend SIGLA  ----->  BFF SIGLA  ----->  Módulo Locus
                                                   |
                                                   v
                                  Servidores
                          (/api/v1/servidores/?status=)
                                        |
                    +-------------------+-------------------+
                    |                                       |
                    v                                       v
          Tabela unica Servidor         HistoricoAtualizacao
          (status ATIVO/VACANCIADO)     (motivo / documento)
                    |                         |
                    |                   HistoricoStatus
                    |                   (ATIVO / VACANCIADO)
                    +-------------------+-------------------+
                                        |
                                        v
                              PostgreSQL + Auditlog
                              (persistência e auditoria)

Tecnologias utilizadas (referência rápida)
------------------------------------------

Para quem precisa de contexto técnico sem entrar no código:

- **Django** — framework web que estrutura o projeto
- **Django REST Framework** — expõe a API consumida pelo BFF e frontend
- **django-filter** — filtros combinados via query string (GET)
- **PostgreSQL** — banco de dados relacional dos cadastros
- **django-auditlog** — registra quem alterou o quê e quando
- **drf-spectacular** — documentação interativa da API (Swagger)
- **Elastic APM** — observabilidade e rastreamento de requisições
- **sigla-sdk** — correlação de logs (``CorrelationIdMiddleware``) e auditoria com JWT
