Regras de negócio
=================

Esta seção descreve as **regras e estruturas de domínio** aplicadas no cadastro de servidores.

Modelo unificado de servidores
------------------------------

O que é
~~~~~~~

Os servidores são modelados em **uma única entidade concreta** (``Servidor``).

O campo ``status`` diferencia o contexto:

- ``ATIVO`` — servidor com vínculo ativo no cargo base.
- ``VACANCIADO`` — servidor cujo vínculo no cargo base foi encerrado.

Por que unificar
~~~~~~~~~~~~~~~~

- Evita duplicar o mesmo RF/CPF em duas tabelas quando o servidor muda de
  situação (ativo → vacanciado → ativo).
- A transição vira atualização do mesmo registro (``status`` +
  ``data_encerramento_vinculo``).
- Mantém endpoints e filtros separados por status sem fragmentar o histórico.

Regras de coerência
~~~~~~~~~~~~~~~~~~~

- Se ``status=VACANCIADO``, ``data_encerramento_vinculo`` é **obrigatória**.
- Se ``status=ATIVO``, ``data_encerramento_vinculo`` deve ficar **vazia**
  (é limpa automaticamente no ``save``).
- Na atualização, ``data_encerramento_vinculo`` só pode ser enviada quando
  o servidor estiver ``ATIVO``: a data é gravada e o registro passa a
  ``VACANCIADO``. Se o servidor já estiver ``VACANCIADO``, o envio do
  campo retorna erro.
- Ao vacanciar via PATCH, é criado um ``HistoricoStatus`` com
  ``status=VACANCIADO`` e ``data`` igual a ``data_encerramento_vinculo``.
- A reativação (``POST /servidores/{rf}/reativar/``) volta o status para
  ``ATIVO``, limpa ``data_encerramento_vinculo`` e grava
  ``HistoricoStatus`` com ``status=ATIVO`` e a data/hora atual.
- ``registro_funcional`` é único na tabela.

Categorias de dados do servidor
-------------------------------

Os campos de ``Servidor`` estão organizados por categoria:

.. list-table:: Categorias cadastrais
   :header-rows: 1
   :widths: 30 70

   * - Categoria
     - Campos principais
   * - **Status**
     - ``status``, ``data_encerramento_vinculo``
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

Domínios padronizados (choices)
-------------------------------

Os campos de domínio controlado utilizam listas de opções centralizadas em ``apps/servidores/constants.py``:

Status
~~~~~~

- ``ATIVO`` — Ativo
- ``VACANCIADO`` — Vacanciado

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

- A listagem usa **GET com query params** via ``django-filter``, além de busca textual (``?search=``) e ordenação (``?ordering=``).
- O endpoint unificado ``/servidores/`` filtra por ``?status=ATIVO`` ou ``?status=VACANCIADO``.
- O identificador público utilizado nas rotas de detalhe, edição e exclusão é o ``registro_funcional``.
- Para vacanciados, também é possível filtrar por intervalo de encerramento (``data_encerramento_vinculo_inicio`` e ``data_encerramento_vinculo_fim``).

Carga inicial de dados
----------------------

A migração ``0002_carga_inicial_servidores`` popula 20 servidores ativos e 20 vacanciados para facilitar desenvolvimento e testes:

- Roda em qualquer ambiente sem falhar, mas **só insere registros** quando ``DJANGO_ENVIRONMENT`` é ``local``, ``qa``, ``test`` ou ``homolog``.
- Em produção, a migração não insere dados de exemplo.
- A carga é idempotente (``get_or_create`` por ``cpf``) e possui função de reversão.

Histórico de atualizações
-------------------------

O que é
~~~~~~~

Além da auditoria automática do ``django-auditlog``, o Locus mantém o modelo
``HistoricoAtualizacao``: registros **manuais** de documento/motivo vinculados
a um servidor, usados para justificar alterações cadastrais relevantes
(ex.: mudança de lotação, readaptação, remoção).

Diferença em relação ao auditlog
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Histórico vs. auditoria
   :header-rows: 1
   :widths: 30 70

   * - Mecanismo
     - Função
   * - ``HistoricoAtualizacao``
     - Registro de negócio criado pela equipe (motivo, data do documento e conteúdo/referência do documento), aninhado ao servidor
   * - ``django-auditlog``
     - Trilha técnica automática de quem alterou o quê e quando nos modelos

Campos
~~~~~~

.. list-table:: Campos do histórico
   :header-rows: 1
   :widths: 35 65

   * - Campo
     - Descrição
   * - ``servidor``
     - FK para ``Servidor`` (cascade; ``related_name=historicos_atualizacao``)
   * - ``motivo``
     - Texto curto descrevendo o motivo da atualização
   * - ``data_documento``
     - Data do documento que embasa a alteração
   * - ``documento``
     - Conteúdo ou referência do documento (texto livre)

Regras
~~~~~~

- O histórico é sempre criado sob o RF do servidor
  (``POST /servidores/{registro_funcional}/historico-atualizacoes/``).
- ``motivo``, ``data_documento`` e ``documento`` são **obrigatórios**.
- O vínculo com o servidor vem da URL; o body **não** envia o RF.
- Aplica-se a servidores ``ATIVO`` e ``VACANCIADO``.
- A listagem retorna apenas os históricos daquele RF, ordenados por
  ``data_documento`` e ``criado_em`` (mais recentes primeiro).
- Remover o servidor remove em cascata os históricos associados.

Exemplo de payload (POST)
~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: json

   {
     "motivo": "Atualização de lotação",
     "data_documento": "2026-03-10",
     "documento": "Ofício nº 123/2026 — transferência de UE"
   }

Histórico de alteração de status
--------------------------------

O modelo ``HistoricoStatus`` registra cada mudança de status do servidor.

Campos
~~~~~~

.. list-table:: Campos do histórico de status
   :header-rows: 1
   :widths: 35 65

   * - Campo
     - Descrição
   * - ``servidor``
     - FK para ``Servidor`` (cascade; ``related_name=historicos_status``)
   * - ``status``
     - ``ATIVO`` ou ``VACANCIADO``
   * - ``data``
     - Data/hora da alteração (datetime)

Regras
~~~~~~

- No PATCH de servidor ativo com ``data_encerramento_vinculo``, o histórico
  recebe ``VACANCIADO`` e a data de encerramento.
- Na reativação, o histórico recebe ``ATIVO`` e a data/hora atual.
- Reativar um servidor que já está ``ATIVO`` retorna ``400``.

Auditoria
---------

Os modelos ``Servidor``, ``HistoricoAtualizacao`` e ``HistoricoStatus``
estão registrados no ``django-auditlog``, registrando automaticamente
alterações (usuário, data/hora e campos modificados).
