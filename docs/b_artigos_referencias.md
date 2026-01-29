# Artigos Científicos - Fundamentação Metodológica Claims Classification

## 1. Machine Learning em Health Financing

**Título:** Machine learning in health financing: benefits, risks and regulatory needs

**Autores:** Inke Mathauer, Maarten Oranje (WHO)

**Publicação:** Bull World Health Organ. 2023 Dec 8;102(3):216–224

**DOI:** 10.2471/BLT.23.290333

**PMCID:** PMC10898280

**URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC10898280/

### Pontos Relevantes:

1. **Tipos de ML aplicados em Health Financing:**
   - Supervised learning (classification, regression, prediction)
   - Unsupervised learning (clustering, outlier detection)

2. **Aplicações documentadas:**
   - Predição de custos de saúde (cost prediction)
   - Análise de claims e detecção de fraudes
   - Risk scoring de pacientes
   - Design de benefícios baseado em análise de claims

3. **Benefícios citados:**
   - Predições mais precisas comparadas a métodos estatísticos tradicionais
   - Revelação de padrões ocultos nos dados
   - Melhor forecasting e eficiência de gastos
   - Redução de tempo de processamento de claims

4. **Metodologia validada:**
   - Supervised learning para classificação e regressão
   - Uso de dados históricos para treinar modelos
   - Comparação de performance entre modelos

---


## 2. Machine Learning para Predição de Claims de Alto Custo

**Título:** Machine Learning Applications for Predicting High-Cost Claims Using Insurance Data

**Autores:** Esmeralda Brati, Alma Braimllari, Ardit Gjeçi

**Publicação:** Data 2025, 10(6), 90

**DOI:** https://doi.org/10.3390/data10060090

**URL:** https://www.mdpi.com/2306-5729/10/6/90

### Pontos Relevantes:

1. **Modelos ML avaliados (mesmos do nosso sistema):**
   - Logistic Regression
   - Decision Tree
   - Random Forest
   - XGBoost
   - K-Nearest Neighbors (KNN)
   - Support Vector Machine (SVM)
   - Naïve Bayes

2. **Métricas de avaliação utilizadas:**
   - Classification Accuracy (CA)
   - Area Under Curve (AUC)
   - Confusion Matrix
   - Error Rates

3. **Resultados principais:**
   - Random Forest: melhor performance (CA = 0.8867, AUC = 0.9437)
   - XGBoost: segundo melhor
   - Logistic Regression: pior performance

4. **Metodologia validada:**
   - Train/Test split para validação
   - Comparação de múltiplos algoritmos
   - Feature importance analysis

5. **Citações relevantes do artigo:**
   > "Machine learning (ML) methods have shown potential in identifying how variables at the individual level relate to each other and can produce accurate and detailed predictions"
   
   > "Random forest model produced the best empirical results... with an accuracy of 86.77% and an area under the curve (AUC) of 0.840"

---


## 3. Reinforcement Learning em Medicina

**Título:** A Primer on Reinforcement Learning in Medicine for Clinicians

**Autores:** Pushkala Jayaraman, Jacob Desman, Moein Sabounchi, Girish N. Nadkarni, Ankit Sakhuja

**Publicação:** npj Digital Medicine 7, Article number: 337 (2024)

**DOI:** https://doi.org/10.1038/s41746-024-01316-0

**URL:** https://www.nature.com/articles/s41746-024-01316-0

**Citações:** 46 | **Acessos:** 27k

### Pontos Relevantes:

1. **Definição de Reinforcement Learning:**
   - RL é um paradigma de machine learning que treina agentes para aprender estratégias de decisão através de interação contínua com o ambiente
   - Processo de tentativa e erro inspirado no aprendizado humano
   - Agente recebe feedback (recompensas ou penalidades)

2. **Aplicações em Healthcare:**
   - Otimização de estratégias de tratamento sequencial
   - Personalização de tratamentos baseada em dados do paciente
   - Melhoria de outcomes e eficiência de recursos
   - Adaptação de intervenções em tempo real

3. **Componentes chave do RL:**
   - Agent (agente)
   - Environment (ambiente)
   - State (estado)
   - Action (ação)
   - Reward (recompensa)
   - Policy (política)

4. **Tipos de RL mencionados:**
   - Model-based RL
   - Model-free RL
   - Policy Gradient methods
   - Actor-Critic methods

5. **Citação relevante:**
   > "RL can model uncertainties, personalize treatments based on patient data, and adapt interventions in real-time, leading to improved patient outcomes, optimized resource utilization, and more efficient healthcare delivery."

---


## 4. Backtesting de Modelos ML

**Título:** Backtesting Strategy for ML Models - A form of cross-validation across time

**Autor:** Dr. Samiran Bera (PhD) - Senior Data Scientist

**Publicação:** Towards AI, May 15, 2022

**URL:** https://pub.towardsai.net/backtesting-of-ml-models-e558dbbea5c8

### Pontos Relevantes:

1. **Definição de Backtesting:**
   - Forma de cross-validation baseada em tempo
   - Divide dados em conjuntos de treino e validação
   - Extensão da cross-validation tradicional

2. **Estratégias de Backtesting:**

| Estratégia | Descrição | Benefícios | Limitações |
|------------|-----------|------------|------------|
| Simple Sampling | Treino e teste mutuamente exclusivos em todas iterações | Simples de implementar, rápido para grandes datasets | Pode sofrer com pouco volume de dados |
| Overlapped | Treino e teste exclusivos apenas na iteração atual | Simples, tempo razoável | Pode sofrer com datasets pequenos |
| Aggregate | Treino acumula dados de iterações anteriores | Adequado volume de dados para treino | Maior tempo computacional |

3. **Aplicabilidade:**
   - Amplamente usado em análise de mercado de ações
   - Aplicável para qualquer validação baseada em tempo
   - Essencial para validar performance de modelos ao longo do tempo

4. **Citação relevante:**
   > "Model performance is critical to any business process and must be validated periodically. To establish the efficacy of model performance, business organizations often resort to techniques such as cross-validation."

---


## 5. Supervised Learning para Predição de Custos de Saúde (Revisão Sistemática)

**Título:** Supervised Learning Methods for Predicting Healthcare Costs: Systematic Literature Review and Empirical Evaluation

**Autores:** Mohammad Amin Morid, Kensaku Kawamoto, Travis Ault, Josette Dorius, Samir Abdelrahman

**Publicação:** AMIA Annu Symp Proc. 2018 Apr 16;2017:1312–1321

**PMCID:** PMC5977561 | **PMID:** 29854200

**URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC5977561/

**Citações:** 129+

### Pontos Relevantes:

1. **Dataset utilizado:**
   - 90,000 indivíduos
   - 6.3 milhões de claims médicos
   - 1.2 milhões de claims de farmácia
   - Período: Outubro 2013 a Outubro 2016

2. **Modelos avaliados (mesmos do nosso sistema):**

| Modelo | Descrição |
|--------|-----------|
| Linear Regression | Regressão linear básica |
| Lasso | Regressão com regularização L1 |
| Ridge | Regressão com regularização L2 |
| Elastic Net | Combinação L1 + L2 |
| CART | Árvore de decisão para regressão |
| M5 | Árvore de regressão com modelo linear |
| Random Forest | Ensemble de árvores de decisão |
| Gradient Boosting | Ensemble com boosting |
| SVM | Support Vector Machine |
| ANN | Artificial Neural Network |

3. **Resultados principais:**
   - **Gradient Boosting**: melhor performance geral e para indivíduos de baixo/médio custo
   - **ANN e Ridge**: melhor performance para indivíduos de alto custo
   - Cost-on-cost prediction: usar custos anteriores para prever custos futuros é tão eficaz quanto usar dados clínicos

4. **Metodologia de validação:**
   - Divisão em período de observação (treino) e período de resultado (teste)
   - Bucketing de custos para lidar com distribuição assimétrica
   - Otimização de hiperparâmetros em 30% dos dados

5. **Citações relevantes:**
   > "Gradient boosting had the best predictive performance overall and for low to medium cost individuals."
   
   > "Cost on cost prediction can match the performance of predictions made using clinical input factors."

---


## 6. Proximal Policy Optimization (PPO) - Algoritmo de Reinforcement Learning

**Título:** Proximal Policy Optimization Algorithms

**Autores:** John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, Oleg Klimov (OpenAI)

**Publicação:** arXiv:1707.06347 [cs.LG], 2017

**DOI:** https://doi.org/10.48550/arXiv.1707.06347

**URL:** https://arxiv.org/abs/1707.06347

**Citações:** 33,688+ (um dos artigos mais citados em RL)

### Pontos Relevantes:

1. **Definição do PPO:**
   - Nova família de métodos de policy gradient para reinforcement learning
   - Alterna entre sampling de dados através de interação com ambiente e otimização de função objetivo "surrogate"

2. **Vantagens do PPO:**
   - Mais simples de implementar que TRPO (Trust Region Policy Optimization)
   - Mais geral e aplicável
   - Melhor sample complexity (empiricamente)
   - Balanço favorável entre complexidade, simplicidade e tempo de execução

3. **Inovação técnica:**
   - Função objetivo que permite múltiplas épocas de minibatch updates
   - Clipping do ratio de probabilidades para estabilidade
   - Evita atualizações muito grandes na política

4. **Aplicações:**
   - Robótica simulada
   - Jogos Atari
   - Controle de sistemas complexos
   - Healthcare (otimização de tratamentos)

5. **Citação do abstract:**
   > "PPO outperforms other online policy gradient methods, and overall strikes a favorable balance between sample complexity, simplicity, and wall-time."

---


## 7. Reinforcement Learning para Healthcare Operations Management

**Título:** Reinforcement learning for healthcare operations management: methodological framework, recent developments, and future research directions

**Autores:** Qihao Wu, Jiangxue Han, Yimo Yan, Yong-Hong Kuo, Zuo-Jun Max Shen

**Publicação:** Health Care Manag Sci. 2025 Apr 9;28(2):298–333

**DOI:** 10.1007/s10729-025-09699-6

**PMCID:** PMC12137509 | **PMID:** 40202690

**URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC12137509/

**Citações:** 18+

### Pontos Relevantes:

1. **Framework de RL em Healthcare:**
   - RL como ferramenta poderosa para problemas de decisão em sistemas complexos
   - Baseado em Markov Decision Process (MDP)
   - Agente inteligente aprende a tomar decisões dado informação atual

2. **Aplicações em Healthcare Operations:**
   - Patient flow scheduling
   - Distribuição de recursos médicos
   - Melhoria de processos de saúde
   - Supply chain farmacêutico
   - Admissão e alta de pacientes

3. **Vantagens do RL sobre métodos tradicionais:**
   - Supera a "curse of dimensionality" de programação dinâmica clássica
   - Não requer modelo completo do sistema
   - Lida com problemas de larga escala
   - Aprende com experiência prévia

4. **Algoritmos mencionados:**
   - PPO (Proximal Policy Optimization)
   - Actor-Critic methods
   - Deep Q-Networks (DQN)
   - Policy Gradient methods

5. **Citação relevante:**
   > "RL has emerged as a powerful tool for decision-making problems in complex systems. Based on prior experience, the RL agent can learn how to make decisions given the current information, effectively mitigating the curse of dimensionality."

---

