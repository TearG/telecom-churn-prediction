# 📊 Telecom X: Customer Churn Prediction & Analysis (Pipeline Completo: Parte 1 + Parte 2)

Este repositório unifica o projeto completo de **Business Science, Engenharia de Dados (ETL) e Machine Learning** focado em diagnosticar e prever a evasão de clientes (*Churn*) da **Telecom X** (base de **+7.200 clientes**, com taxa histórica de evasão de **26,54%**), desenvolvido originalmente nas Etapas 1 e 2 do Desafio de Data Science do Programa **Alura ONE**.

O projeto cobre de ponta a ponta o ciclo de vida de dados: **Extração de API JSON aninhada**, **Transformação e Limpeza (ETL)**, **Análise Exploratória de Dados (EDA)**, **Balanceamento de Classes (SMOTE)**, **Seleção de Variáveis** e **Modelagem Preditiva Supervisionada (Random Forest)**.

---

## 🛠️ Stack Tecnológica & Bibliotecas
* **Linguagem & Gerenciamento:** Python 3.11+ · Poetry (`pyproject.toml`)
* **Engenharia & Manipulação de Dados:** `pandas` (`pd.json_normalize`, limpeza e tipagem), `requests`, `json`
* **Machine Learning & Pré-processamento:** `scikit-learn` (`RandomForestClassifier`, `train_test_split`, métricas), `imbalanced-learn` (`SMOTE`), *One-Hot Encoding* (`pd.get_dummies`)
* **Visualização Estatística:** `seaborn`, `matplotlib` (`countplot`, `histplot`, `heatmap`)

---

## 📁 Estrutura Unificada do Projeto
```text
telecom-churn-prediction/
├── data/
│   └── dados_tratados_telecom.csv               # Base consolidada e higienizada na Etapa 1
├── notebooks/
│   ├── 01_TelecomX_EDA_ETL.ipynb                # Parte 1: Extração (API/JSON), Limpeza e EDA
│   └── 02_TelecomX_Modelos_Preditivos.ipynb     # Parte 2: Encoding, SMOTE, Feature Selection e ML
├── pyproject.toml                               # Dependências reprodutíveis (Poetry)
└── README.md                                    # Documentação Executiva e Técnica Unificada
```

---

## 🎯 Etapa 1: ETL & Análise Exploratória (EDA)
Na primeira fase (`01_TelecomX_EDA_ETL.ipynb`), os dados brutos foram consumidos diretamente de uma API REST em formato `JSON` com dicionários aninhados:
* **Extração (`Extract`):** Expansão das chaves hierárquicas com `pd.json_normalize()` para estruturar o DataFrame analítico.
* **Transformação e Limpeza (`Transform`):**
  * Conversão da coluna `TotalCharges` (Gastos Totais) de texto (`object`) para ponto flutuante (`float`), tratando registros em branco de clientes no primeiro mês de contrato (`0.0`).
  * Padronização, remoção de prefixos técnicos e localização completa de colunas e categorias para português.
* **Análise Exploratória (`Load & Analysis`):** Cruzamento de variáveis categóricas (`countplot`), distribuições contínuas de *Tenure* e gastos (`histplot`) e matriz de correlação (`heatmap`).

### 💡 Principais Insights de Negócio (Etapa 1):
1. **O Contrato Mensal é o Maior Risco:** Clientes com planos mensais concentram a esmagadora maioria dos cancelamentos, enquanto contratos anuais e bienais apresentam alta retenção.
2. **Curva de Abandono Precoce (Primeiros 90 dias):** Há uma concentração severa de evasão nos primeiros 3 meses de assinatura. Superada essa barreira inicial, a fidelidade aumenta drasticamente.
3. **Fibra Óptica sob Alerta:** Clientes de Fibra Óptica cancelam proporcionalmente muito mais do que usuários de DSL, sinalizando gargalos de estabilidade técnica ou percepção de preço.
4. **Sensibilidade a Faturas Elevadas:** A maior densidade de cancelamentos ocorre quando a fatura mensal atinge a faixa entre **R\$ 70,00 e R\$ 110,00**.

---

## 🤖 Etapa 2: Modelagem Preditiva (Machine Learning)
Na segunda fase (`02_TelecomX_Modelos_Preditivos.ipynb`), a base tratada passou por um pipeline rigoroso de preparação e treinamento supervisionado:
* **One-Hot Encoding:** Conversão das variáveis categóricas em colunas binárias (`0` e `1`), gerando uma matriz otimizada de **31 features**.
* **SMOTE (*Synthetic Minority Over-sampling Technique*):** Correção do desbalanceamento original (**26,54% Churn** vs. **73,46% Não-Churn**) para proporção equilibrada **50/50**, totalizando **10.348 registros** sintéticos e reais.
* **Feature Selection:** Filtragem por correlação cruzada (descartando ruídos com coeficiente entre `-0.05` e `+0.05`).

### 📊 Desempenho do Modelo (`RandomForestClassifier` — 70% Treino / 30% Teste)
* **Acurácia Global:** **83,12%**
* **Recall (Sensibilidade para Churn):** **84,00%**

> **Impacto de Negócio:** O **Recall de 84%** garante que o modelo identifique preventivamente **84 de cada 100 clientes** prestes a cancelar, permitindo que o time de *Customer Success* acione réguas de retenção antes da perda da receita recorrente (MRR).

### 🏆 Importância das Variáveis (*Feature Importance*)
Os 3 maiores preditores de Churn identificados pelo modelo são:
1. **Gasto Total Acumulado** (*TotalCharges*)
2. **Gasto Mensal Atual** (*MonthlyCharges*)
3. **Tempo de Contrato / Fidelidade** (*Tenure* em meses)

---

## 📌 Recomendações Estratégicas para o Negócio
* **Campanhas de Migração de Ciclo:** Oferecer descontos progressivos para migrar clientes do plano Mensal para planos Anuais/Bienais.
* **Régua Crítica de Onboarding (0–90 dias):** Acompanhamento proativo de suporte e sucesso do cliente nos 3 primeiros meses.
* **Auditoria Técnica e Comercial em Fibra Óptica:** Revisar estabilidade de rede e competitividade tarifária na faixa de R\$ 70 a R\$ 110.

---
*Desenvolvido por **Vanessa de Carvalho Faria** — Cientista de Dados & Especialista em IA.*

