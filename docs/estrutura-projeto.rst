Estrutura do projeto
====================

Esta seção explica **cada pasta do repositório** e o papel de cada módulo dentro de ``apps/``.

Visão da árvore principal
-------------------------

.. code-block:: text

   locus-backend/
   ├── apps/              # Módulos de negócio (Django apps)
   ├── config/            # Configurações do projeto Django
   ├── docs/              # Documentação Sphinx (este material)
   ├── requirements/      # Dependências Python por ambiente
   ├── manage.py          # Ponto de entrada do Django
   ├── Dockerfile         # Imagem Docker da API
   ├── docker-compose.yml # Ambiente local (API + banco)
   ├── pyproject.toml     # Configuração de lint, formatação, mypy e pytest
   └── Makefile           # Comandos úteis de desenvolvimento

Pasta ``apps/``
---------------

É onde ficam os **módulos de negócio**. Cada subpasta é um "app" Django com responsabilidade bem definida.

``apps/core/``
~~~~~~~~~~~~~~

**O que faz:** Fornece a base comum usada por todos os outros apps e o endpoint de verificação de saúde.

**Para que serve:** Evita repetir código. Todo modelo do sistema herda de ``BaseModel``, que já traz:

- Identificador interno numérico (``id``)
- Identificador público (``uuid``), usado na API
- Data de criação (``criado_em``)
- Data da última atualização (``atualizado_em``)

**Principais partes internas:**

.. list-table:: Módulos do app core
   :header-rows: 1
   :widths: 35 65

   * - Subpasta / arquivo
     - Função
   * - ``models.py``
     - Modelo abstrato ``BaseModel``
   * - ``api/views.py``
     - Endpoint ``GET /health``
   * - ``api/urls.py``
     - Registro da rota de health check
   * - ``tests/``
     - Testes automatizados do health check

``apps/servidores/``
~~~~~~~~~~~~~~~~~~~~

**O que faz:** Gerencia o cadastro e a consulta de **servidores ativos** e **servidores vacanciados**.

**Para que serve:**

- Armazenar dados funcionais, de atividade, lotação, exercício, readaptação e concurso
- Expor endpoints REST independentes para ativos e vacanciados
- Filtrar, buscar e ordenar registros via query params
- Disponibilizar carga inicial controlada por ambiente

**Principais partes internas:**

.. list-table:: Módulos do app servidores
   :header-rows: 1
   :widths: 35 65

   * - Subpasta / arquivo
     - Função
   * - ``models/base.py``
     - Modelo abstrato ``ServidorBase`` com campos comuns por categoria
   * - ``models/ativo.py``
     - Modelo concreto ``ServidorAtivo``
   * - ``models/vacanciado.py``
     - Modelo concreto ``ServidorVacanciado``
   * - ``constants.py``
     - Choices de situação funcional, atividade, vaga, lotação e readaptação
   * - ``serializers.py``
     - Serializers DRF para ativos e vacanciados
   * - ``filters.py``
     - FilterSets para filtragem via GET
   * - ``api/views.py``
     - ViewSets ``ServidorAtivoViewSet`` e ``ServidorVacanciadoViewSet``
   * - ``api/urls.py``
     - Registro das rotas no ``DefaultRouter``
   * - ``data/carga_inicial.py``
     - Massa de dados inicial (20 ativos + 20 vacanciados)
   * - ``migrations/``
     - Migrações de esquema e carga inicial condicional
   * - ``admin.py``
     - Configuração do Django Admin

Pasta ``config/``
-----------------

**O que faz:** Configurações centrais do projeto Django.

.. list-table:: Arquivos de configuração
   :header-rows: 1
   :widths: 25 75

   * - Arquivo
     - Função
   * - ``settings.py``
     - Banco de dados, apps, CORS, DRF, JWT, logging JSON, Elastic APM e Swagger
   * - ``settings_test.py``
     - Configuração usada pelos testes automatizados
   * - ``urls.py``
     - Rotas raiz (``/health``, ``/api/v1/``, ``/admin/``, ``/api/docs/``) e prefixo ``MS_PATH`` fora de ``local``
   * - ``wsgi.py``
     - Ponto de entrada WSGI para produção

Pasta ``requirements/``
-----------------------

**O que faz:** Lista as **dependências Python** do projeto, separadas por ambiente.

.. list-table:: Arquivos de dependências
   :header-rows: 1
   :widths: 25 75

   * - Arquivo
     - Conteúdo
   * - ``base.txt``
     - Dependências essenciais (Django, DRF, PostgreSQL, auditlog, drf-spectacular, Elastic APM, ``sigla-sdk``)
   * - ``local.txt``
     - Desenvolvimento (pytest, ruff, black, mypy, Sphinx, debug toolbar)
   * - ``production.txt``
     - Produção (gunicorn)

Pasta ``docs/``
---------------

**O que faz:** Contém esta documentação em formato reStructuredText (``.rst``) e a configuração do Sphinx.

**Para que serve:** Gerar o site HTML de documentação com ``make docs`` ou ``sphinx-build``.

Arquivos na raiz
----------------

.. list-table:: Arquivos na raiz do projeto
   :header-rows: 1
   :widths: 25 75

   * - Arquivo
     - Função
   * - ``manage.py``
     - Comando Django (migrações, servidor, superusuário)
   * - ``docker-compose.yml``
     - Sobe API e PostgreSQL juntos
   * - ``Dockerfile``
     - Constrói a imagem Docker da API
   * - ``Makefile``
     - Atalhos: testes, lint, migrações e documentação
   * - ``pyproject.toml``
     - Regras de ruff, black, isort, mypy, coverage e pytest
   * - ``README.md``
     - Visão técnica rápida e instruções de execução

API — endpoints principais (referência)
---------------------------------------

Para consulta rápida, os principais caminhos da API (prefixo ``/api/v1/``; em ambientes não-locais, prefixados por ``MS_PATH``):

**Health**

- ``GET /health`` — Verificação de disponibilidade do serviço

**Servidores ativos**

- ``GET /api/v1/servidores-ativos/`` — Listar e filtrar servidores ativos
- ``POST /api/v1/servidores-ativos/`` — Criar servidor ativo
- ``GET /api/v1/servidores-ativos/{uuid}/`` — Detalhes
- ``PUT / PATCH /api/v1/servidores-ativos/{uuid}/`` — Atualizar
- ``DELETE /api/v1/servidores-ativos/{uuid}/`` — Remover

**Servidores vacanciados**

- ``GET /api/v1/servidores-vacanciados/`` — Listar e filtrar servidores vacanciados
- ``POST /api/v1/servidores-vacanciados/`` — Criar servidor vacanciado
- ``GET /api/v1/servidores-vacanciados/{uuid}/`` — Detalhes
- ``PUT / PATCH /api/v1/servidores-vacanciados/{uuid}/`` — Atualizar
- ``DELETE /api/v1/servidores-vacanciados/{uuid}/`` — Remover

A documentação interativa da API (Swagger) está disponível em ``/api/docs/`` quando o servidor está rodando.
