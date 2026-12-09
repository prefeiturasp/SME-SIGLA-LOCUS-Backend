Regras de negócio
=================

Esta seção descreve as **regras e estruturas de domínio** aplicadas no cadastro de servidores ativos e vacanciados.

Separação entre ativos e vacanciados
------------------------------------

O que é
~~~~~~~

Os servidores são modelados em **duas entidades concretas distintas** que compartilham uma base comum abstrata (``ServidorBase``):

- **Servidor ativo** (``ServidorAtivo``): servidor com vínculo ativo no cargo base.
- **Servidor vacanciado** (``ServidorVacanciado``): servidor cujo vínculo no cargo base foi encerrado.

Por que separar
~~~~~~~~~~~~~~~

- Evita campos nulos desnecessários e regras condicionais misturadas na mesma tabela.
- Mantém endpoints, filtros e auditoria independentes para cada contexto.
- Garante que ``data_encerramento_vinculo`` seja obrigatória somente para vacanciados.

Categorias de dados do servidor
-------------------------------

Os campos comuns de ``ServidorBase`` estão organizados por categoria:

.. list-table:: Categorias cadastrais
   :header-rows: 1
   :widths: 30 70

   * - Categoria
     - Campos principais
   * - **Identificação**
     - ``nome``, ``registro_funcional`` (RF), ``cpf``
   * - **Dados funcionais**
     - ``cl``, ``vinculo``, ``cargo_atual``, ``codigo_cargo``, ``situacao_funcional``
   * - **Atividade**
     - ``atividade``, ``data_retorno_afastamento``, ``tipo_vaga_ocupada``, ``realocado``
   * - **Unidade de lotação**
     - ``lotacao_codigo_eol``, ``lotacao_tipo_ue``, ``lotacao_dre``, ``lotacao_dre_codigo``, ``lotacao_nome_ue``, ``tipo_lotacao``
   * - **Unidade de exercício**
     - ``exercicio_codigo_eol``, ``exercicio_tipo_ue``, ``exercicio_dre``, ``exercicio_dre_codigo``, ``exercicio_nome_ue``
   * - **Readaptação funcional**
     - ``readaptacao_tipo_laudo``, ``readaptacao_atividade``
   * - **Dados do concurso**
     - ``classificacao_geral``, ``classificacao_nna``, ``classificacao_pcd``, ``data_convocacao``, ``data_escolha``, ``data_nomeacao``
   * - **Informações adicionais**
     - ``liminar``, ``remocao``

Em ``ServidorVacanciado``, acrescenta-se a categoria:

- **Encerramento do vínculo**: ``data_encerramento_vinculo`` (obrigatória).

Domínios padronizados (choices)
-------------------------------

Os campos de domínio controlado utilizam listas de opções centralizadas em ``apps/servidores/constants.py``:

Situação funcional do cargo base
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- ``ATIVO`` — Ativo
- ``AFASTADO`` — Afastado
- ``EM_EXERCICIO`` — Em exercicio
- ``ENCERRADO`` — Encerrado

Tipo de vaga ocupada
~~~~~~~~~~~~~~~~~~~~

- ``VAGA_DEFINITIVA`` — Vaga definitiva
- ``VAGA_PRECÁRIA`` — Vaga precária
- ``VAGA_OCUPADA`` — Vaga ocupada

Tipo de lotação
~~~~~~~~~~~~~~~

- ``DEFINITIVA`` — Definitiva
- ``PRECÁRIA`` — Precária

Readaptação funcional
~~~~~~~~~~~~~~~~~~~~~

- **Tipo de laudo**: ``TEMPORÁRIO``, ``TRABALHO``, ``DEFINITIVO``, ``GRUPO``
- **Atividade (readaptação)**: ``DOCENTE``, ``APOIO_À_EQUIPE_GESTORA``, ``APOIO_À_SECRETARIA_ESCOLAR_E_FAMÍLIAS``

Atividade
~~~~~~~~~

Inclui as 36 opções oficiais de atividade (ex.: ``REGÊNCIA``, ``AFASTADO``, ``PAP``, ``POED``, ``POEI``, ``POA``, ``PAEE``, ``PAAI``, ``LAUDO_MÉDICO``, ``CLASSE_BILÍNGUE``, entre outras), sempre armazenadas em maiúsculas com underscore entre palavras.

Consultas e filtros
-------------------

- A listagem de ativos e vacanciados utiliza **GET com query params** via ``django-filter``, além de busca textual (``?search=``) e ordenação (``?ordering=``).
- O identificador público utilizado nas rotas de detalhe, edição e exclusão é o ``uuid``.
- Para vacanciados, também é possível filtrar por intervalo de encerramento (``data_encerramento_vinculo_inicio`` e ``data_encerramento_vinculo_fim``).

Carga inicial de dados
----------------------

A migração ``0002_carga_inicial_servidores`` popula 20 servidores ativos e 20 vacanciados para facilitar desenvolvimento e testes:

- Roda em qualquer ambiente sem falhar, mas **só insere registros** quando ``DJANGO_ENVIRONMENT`` é ``local``, ``qa``, ``test`` ou ``homolog``.
- Em produção, a migração não insere dados de exemplo.
- A carga é idempotente (``get_or_create`` por ``cpf``) e possui função de reversão.

Auditoria
---------

Os modelos ``ServidorAtivo`` e ``ServidorVacanciado`` estão registrados no ``django-auditlog``, registrando automaticamente alterações cadastrais (usuário, data/hora e campos modificados).
