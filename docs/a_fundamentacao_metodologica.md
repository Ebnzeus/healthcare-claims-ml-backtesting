# Fundamentação Teórica da Metodologia de Classificação e Backtesting de Sinistros

**Autor:** Elizeu Barboza do Nascimento 

**Data:** 05 de Janeiro de 2026

## Introdução

Este documento apresenta a fundamentação teórica por trás da metodologia de classificação de sinistros e do sistema de backtesting implementado. A abordagem combina técnicas de **Machine Learning (ML) supervisionado** para predição de custos e **Reinforcement Learning (RL)** para otimização da seleção de modelos, validada por um rigoroso processo de **backtesting temporal**. O objetivo é fornecer aos gestores e equipes técnicas uma visão clara e embasada das práticas adotadas, alinhadas com o estado da arte em ciência de dados aplicada ao setor de seguros e saúde.

## 1. Machine Learning Supervisionado para Predição de Custos

A primeira etapa do processo consiste em treinar múltiplos modelos de machine learning para prever os custos futuros dos sinistros. Esta abordagem é amplamente validada na literatura científica como uma maneira eficaz de identificar padrões e realizar predições precisas em dados complexos de saúde e seguros.

### 1.1. Metodologia de Múltiplos Modelos

O sistema utiliza um conjunto diversificado de algoritmos de regressão e classificação, incluindo **Random Forest, Gradient Boosting, Regressão Linear, Ridge, Lasso, Elastic Net, Decision Tree, SVM, KNN e Naive Bayes**. A utilização de múltiplos modelos (ensemble) é uma prática recomendada para aumentar a robustez e a precisão das predições, uma vez que diferentes algoritmos capturam diferentes nuances nos dados [2][5].

Uma revisão sistemática conduzida por Morid et al. (2018) avaliou empiricamente o desempenho de vários desses métodos em um grande dataset de sinistros médicos e de farmácia. Os resultados demonstraram a superioridade dos métodos de ensemble:

> "Nesta análise comparativa, o **gradient boosting teve o melhor desempenho preditivo geral** e para indivíduos de baixo a médio custo. Para indivíduos de alto custo, a Rede Neural Artificial (ANN) e o modelo de regressão Ridge... tiveram o maior desempenho." [5]

Isso corrobora a abordagem de testar múltiplos modelos para encontrar o mais adequado para diferentes segmentos de custo, exatamente como nosso sistema faz ao selecionar o "melhor modelo" para cada usuário.

### 1.2. Predição de Custo sobre Custo ("Cost-on-Cost Prediction")

Uma das principais premissas da nossa metodologia é que **custos passados são fortes preditores de custos futuros**. Em vez de depender exclusivamente de dados clínicos complexos, o sistema foca em características de custo históricas para treinar os modelos. Esta abordagem, conhecida como "cost-on-cost prediction", é validada por diversos estudos como sendo tão ou mais eficaz que modelos que incluem centenas de variáveis clínicas.

O mesmo estudo de Morid et al. (2018) concluiu que:

> "A predição de custo sobre custo pode igualar o desempenho de predições feitas usando fatores de entrada clínicos." [5]

Isso simplifica o processo de engenharia de features, aumenta a interpretabilidade e reduz a dependência de dados clínicos que podem ser de difícil acesso ou processamento, sem sacrificar a performance preditiva.

## 2. Reinforcement Learning (RL) para Seleção de Modelos

Após o treinamento dos modelos de ML, o sistema utiliza um framework de **Reinforcement Learning (RL)** para selecionar dinamicamente o melhor modelo para cada caso. O RL é um paradigma avançado de IA que treina um "agente" para tomar decisões ótimas em um ambiente complexo, aprendendo através de tentativa e erro para maximizar uma recompensa.

No nosso contexto:
- **Agente:** O sistema de seleção de modelos.
- **Ação:** Escolher um dos 14 modelos de ML treinados.
- **Estado:** As características do sinistro/usuário atual.
- **Recompensa:** Acurácia da predição do modelo escolhido (diferença entre o valor predito e o valor real).

O uso de RL é particularmente adequado para problemas de decisão sequencial e otimização, como a seleção contínua do melhor algoritmo preditivo. A literatura destaca a capacidade do RL para lidar com incertezas e personalizar decisões, o que é ideal para o ambiente dinâmico de sinistros de saúde [3][7].

> "O RL pode modelar incertezas, personalizar tratamentos com base nos dados do paciente e adaptar intervenções em tempo real, levando a melhores resultados para os pacientes, utilização otimizada de recursos e uma prestação de cuidados de saúde mais eficiente." [3]

O algoritmo específico utilizado, **Proximal Policy Optimization (PPO)**, é um dos mais avançados e robustos da atualidade, desenvolvido pela OpenAI. Ele é conhecido por sua estabilidade, simplicidade e eficiência de amostragem, superando outros métodos de policy gradient online [6].

## 3. Backtesting Temporal

Para validar a performance e a estabilidade do sistema ao longo do tempo, foi implementada uma rigorosa estratégia de **backtesting**. O backtesting é uma forma de validação cruzada temporal, essencial para qualquer modelo que opere sobre dados que evoluem com o tempo, como é o caso dos sinistros.

> "A performance do modelo é crítica para qualquer processo de negócio e deve ser validada periodicamente. Para estabelecer a eficácia da performance do modelo, as organizações frequentemente recorrem a técnicas como a validação cruzada." [4]

O método implementado em nosso sistema segue a estratégia de **janela deslizante (sliding window)**, onde o modelo é treinado em um período de tempo (ex: 24 meses) e testado no período subsequente (ex: 1 mês). A janela então "desliza" no tempo, e o processo é repetido. Isso garante que o modelo seja constantemente avaliado em dados novos e não vistos, simulando como ele se comportaria em produção.

Esta abordagem permite:
- **Avaliar a robustez do modelo** a mudanças na distribuição dos dados (concept drift).
- **Gerar métricas de performance realistas** e fora da amostra (out-of-sample).
- **Construir confiança** na capacidade do modelo de generalizar para o futuro.

## Conclusão

A metodologia empregada no sistema de classificação de sinistros é robusta e fundamentada em práticas de ponta da ciência de dados. A combinação de um **ensemble de modelos de Machine Learning supervisionado**, a otimização da seleção de modelos via **Reinforcement Learning (PPO)** e a validação contínua através de **backtesting temporal** cria um sistema preditivo poderoso, adaptável e confiável. Esta abordagem não apenas segue as melhores práticas documentadas na literatura científica, mas também as aplica de forma pragmática para resolver um problema de negócio crítico.

## Referências

[1] Mathauer, I., & Oranje, M. (2023). Machine learning in health financing: benefits, risks and regulatory needs. *Bull World Health Organ*, 102(3), 216–224. [https://pmc.ncbi.nlm.nih.gov/articles/PMC10898280/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10898280/)

[2] Brati, E., Braimllari, A., & Gjeçi, A. (2025). Machine Learning Applications for Predicting High-Cost Claims Using Insurance Data. *Data*, 10(6), 90. [https://www.mdpi.com/2306-5729/10/6/90](https://www.mdpi.com/2306-5729/10/6/90)

[3] Jayaraman, P., et al. (2024). A Primer on Reinforcement Learning in Medicine for Clinicians. *npj Digital Medicine*, 7, 337. [https://www.nature.com/articles/s41746-024-01316-0](https://www.nature.com/articles/s41746-024-01316-0)

[4] Bera, S. (2022). Backtesting Strategy for ML Models. *Towards AI*. [https://pub.towardsai.net/backtesting-of-ml-models-e558dbbea5c8](https://pub.towardsai.net/backtesting-of-ml-models-e558dbbea5c8)

[5] Morid, M. A., et al. (2018). Supervised Learning Methods for Predicting Healthcare Costs: Systematic Literature Review and Empirical Evaluation. *AMIA Annu Symp Proc*, 2017, 1312–1321. [https://pmc.ncbi.nlm.nih.gov/articles/PMC5977561/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5977561/)

[6] Schulman, J., et al. (2017). Proximal Policy Optimization Algorithms. *arXiv:1707.06347*. [https://arxiv.org/abs/1707.06347](https://arxiv.org/abs/1707.06347)

[7] Wu, Q., et al. (2025). Reinforcement learning for healthcare operations management: methodological framework, recent developments, and future research directions. *Health Care Manag Sci*, 28(2), 298–333. [https://pmc.ncbi.nlm.nih.gov/articles/PMC12137509/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12137509/)
