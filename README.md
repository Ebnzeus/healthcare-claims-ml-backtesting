# Healthcare Claims ML Backtesting Framework

![PySpark](https://img.shields.io/badge/PySpark-3.5.0-orange)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Reinforcement Learning](https://img.shields.io/badge/RL-PPO-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

Framework completo para predição de custos de sinistros de saúde utilizando um ensemble de modelos de Machine Learning, otimização com Reinforcement Learning (PPO) e validação rigorosa através de backtesting temporal.

## Tabela de Conteúdos

- [Visão Geral da Metodologia](#visão-geral-da-metodologia)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Como Utilizar](#como-utilizar)
- [Fundamentação Teórica](#fundamentação-teórica)
- [Referências](#referências)
- [Licença](#licença)

## Visão Geral da Metodologia

A abordagem combina três pilares principais para criar um sistema de predição de custos robusto, adaptável e confiável:

1.  **Machine Learning Supervisionado (Ensemble)**: Treinamento de 14 modelos de regressão e classificação (incluindo Random Forest, Gradient Boosting, e XGBoost) para prever custos futuros com base em dados históricos de sinistros ("cost-on-cost prediction").

2.  **Reinforcement Learning (PPO)**: Utilização do algoritmo Proximal Policy Optimization (PPO) da OpenAI para selecionar dinamicamente o melhor modelo de ML para cada sinistro, otimizando a acurácia da predição em tempo real.

3.  **Backtesting Temporal**: Validação contínua da performance do sistema utilizando uma estratégia de janela deslizante (sliding window), garantindo que os modelos sejam avaliados em dados novos e não vistos, simulando o comportamento em produção.

## Estrutura do Projeto

```
healthcare-claims-ml-backtesting/
├── src/
│   ├── 01_main_ml_training.py         # (Exemplo) Código principal de treino dos 14 modelos
│   └── 02_backtesting_post_processing.py # Código de backtesting e geração de tabelas
├── docs/
│   └── a_fundamentacao_metodologica.md  # Documento com a fundamentação teórica
├── examples/
│   └── run_backtesting.py             # Exemplo de como executar o pipeline
├── tests/
│   └── test_data_integrity.py         # (Exemplo) Testes de unidade
├── README.md                          # Documentação principal do projeto
└── LICENSE                            # Licença MIT
```

## Como Utilizar

1.  **Configuração do Ambiente**: Certifique-se de ter um ambiente Spark com PySpark 3.5+ e Python 3.11+.

2.  **Treinamento dos Modelos**: Execute o script principal de treinamento (ex: `src/01_main_ml_training.py`) para treinar os 14 modelos de ML e salvar os artefatos.

3.  **Execução do Backtesting**: Execute o script `src/02_backtesting_post_processing.py`. Ele irá:
    *   Carregar os dados históricos de sinistros.
    *   Carregar as predições futuras geradas pelo script principal.
    *   Simular os valores de treino para cada um dos 8 modelos de regressão.
    *   Juntar os dados e calcular métricas de acurácia (erro absoluto/percentual).
    *   Gerar duas tabelas finais no Unity Catalog:
        *   `claims_backtesting_detalhado`: Todos os modelos, para cada usuário e mês.
        *   `claims_backtesting_consolidado`: Apenas o melhor modelo (maior acurácia de treino) para cada usuário e mês.

## Fundamentação Teórica

A metodologia é embasada em práticas de ponta da ciência de dados, validadas por uma série de artigos científicos de alta credibilidade. A combinação de ensemble de modelos, otimização com RL e validação com backtesting temporal garante um sistema preditivo poderoso e confiável.

Para uma explicação detalhada, consulte o documento [Fundamentação Teórica da Metodologia](./docs/a_fundamentacao_metodologica.md).

## Referências

O desenvolvimento deste framework foi baseado nas seguintes publicações científicas:

1.  **Machine Learning in Health Financing**: Mathauer, I., & Oranje, M. (2023). *Bull World Health Organ*.
2.  **Predicting High-Cost Claims**: Brati, E., et al. (2025). *Data*.
3.  **Reinforcement Learning in Medicine**: Jayaraman, P., et al. (2024). *npj Digital Medicine*.
4.  **Backtesting Strategy for ML Models**: Bera, S. (2022). *Towards AI*.
5.  **Supervised Learning for Healthcare Costs**: Morid, M. A., et al. (2018). *AMIA Annu Symp Proc*.
6.  **Proximal Policy Optimization Algorithms**: Schulman, J., et al. (2017). *arXiv:1707.06347*.
7.  **RL for Healthcare Operations**: Wu, Q., et al. (2025). *Health Care Manag Sci*.

## Licença

Este projeto está licenciado sob a Licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
