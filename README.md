# 📊 Telecom X: Customer Churn Prediction & Analysis

Este projeto é um caso completo de **Business Science & Data Science** focado em reduzir a evasão de clientes (Churn) da **Telecom X**, uma empresa fictícia de telecomunicações. 

O projeto cobre todo o ciclo de desenvolvimento de uma solução de dados: **Extração, Transformação e Carga (ETL)**, **Análise Exploratória de Dados (EDA)**, **Tratamento de Dados Desbalanceados (SMOTE)** e desenvolvimento de **Modelos Preditivos de Machine Learning (Random Forest)**.

---

## 📁 Estrutura do Projeto
```text
telecom-churn-prediction/
├── notebooks/
│   ├── 01_TelecomX_EDA_ETL.ipynb           # Extração (API/JSON), Limpeza e Análise Exploratória
│   └── 02_TelecomX_Modelos_Preditivos.ipynb  # Balanceamento (SMOTE), Seleção de Features e Machine Learning
└── README.md                                # Documentação Executiva
```

---

## 🎯 Etapa 1: ETL & Análise Exploratória (EDA)
Na primeira fase, os dados foram extraídos de uma API externa em formato JSON e estruturados usando técnicas de normalização do Pandas.

### Principais Insights de Negócio Encontrados:
1. **O Contrato Mensal é o Maior Risco:** Clientes com planos mensais representam a grande maioria dos cancelamentos. Planos de longo prazo (anual/bienal) possuem alta retenção.
2. **Curva de Abandono Precoce:** Há uma concentração severa de cancelamentos nos primeiros 3 meses de contrato. Superada essa fase, a lealdade do cliente aumenta significativamente.
3. **Fibra Óptica sob Alerta:** Clientes com planos de Fibra Óptica cancelam mais do que aqueles com planos DSL convencionais, sugerindo problemas de precificação ou falhas na qualidade do serviço.
4. **Impacto de Faturas Elevadas:** A maior faixa de evasão ocorre quando os gastos mensais se situam entre R$ 70,00 e R$ 110,00.

---

## 🤖 Etapa 2: Modelagem Preditiva (Machine Learning)
Para treinar a Inteligência Artificial, os dados passaram por um pipeline rigoroso de preparação:
* **One-Hot Encoding:** Variáveis categóricas foram convertidas em variáveis binárias (resultando em 31 features).
* **SMOTE (Oversampling):** O desbalanceamento original (26% Churn / 74% Não-Churn) foi corrigido para 50/50, criando instâncias sintéticas da classe minoritária e totalizando 10.348 registros para treino/teste.
* **Feature Selection:** Remoção de variáveis com baixa correlação linear para reduzir ruído do modelo.

### 📊 Desempenho do Modelo (Random Forest Classifier)
O modelo final foi treinado em uma divisão de 70% treino e 30% teste:
* **Acurácia Geral:** **83,12%**
* **Recall (Sensibilidade para Churn):** **84%**

> **Nota de Negócio:** O **Recall de 84%** significa que a IA é capaz de identificar previamente **84 em cada 100 clientes** que pretendem cancelar o serviço. Isso permite que a equipe de Customer Success/Retenção aja de forma altamente preventiva, evitando perdas financeiras significativas.

### 💡 Importância das Variáveis (Feature Importance)
O modelo revelou que os 3 fatores que mais explicam a decisão do cliente de evadir são:
1. **Gasto Total:** O volume financeiro acumulado investido pelo cliente.
2. **Gasto Mensal:** O valor da fatura atual.
3. **Meses de Contrato (Tenure):** O tempo de relacionamento e fidelidade com a marca.

---

## 📌 Recomendações Estratégicas para o Negócio
* **Campanhas de Fidelidade:** Oferecer incentivos agressivos para migração de clientes do plano Mensal para os planos Anuais.
* **Programa de Onboarding:** Focar no suporte personalizado ao cliente durante os primeiros 90 dias (onde ocorre o pico de evasão).
* **Auditoria técnica em Fibra Óptica:** Investigar se a infraestrutura de Fibra Óptica está apresentando falhas técnicas recorrentes ou se a concorrência possui ofertas com melhor custo-benefício.

---
*Desenvolvido por Vanessa de Carvalho Faria, Especialista em IA & Dados.*
