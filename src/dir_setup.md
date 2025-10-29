Sujeito a alterações

src/
  frontend/          # React, Vue ou outra SPA (componentes, páginas, assets, etc.)
    components/
    pages/
    services/
    assets/

  backend/           # API (Node, Python, etc.)
    app/             # Código principal (rotas, controladores, serviços)
    models/          # Modelos de dados / ORM
    utils/           # Funções auxiliares
    config/          # Configurações de ambiente, conexão DB
    tests/           # Testes unitários

  datascience/       # Pipeline de ciência de dados
    data/
    notebooks/       # Jupyter/Exploração inicial
    preprocessing/   # Scripts de limpeza/engenharia de features
    models/          # Treinamento, salvamento e versionamento de modelos
    evaluation/      # Métricas e relatórios
    serving/         # Código para expor modelo (ex.: FastAPI, Flask, MLflow)
    utils/           # Funções comuns (plot, transformação, etc.)
    venv/            # Virtual Enviorment necessário para rodar 