# 🚕 Zuber Chicago: Análise de Mobilidade & Teste de Hipóteses Estatísticas

> **Result:** Rainy Saturdays add 6-8 minutes to Loop to O'Hare trips (t-test, p < 0.05); Loop and River North lead drop-offs.

## 📌 Contexto & Objetivo
A Zuber é uma nova empresa de compartilhamento de caronas que está sendo lançada em Chicago. O objetivo deste projeto é analisar padrões de mobilidade urbana, entender as preferências dos passageiros em relação às empresas de táxi/transporte e testar a hipótese estatística sobre o impacto das condições meteorológicas (dias chuvosos) na duração das corridas.

---

## 📊 Análise Visual & Teste de Hipóteses

- Identificação dos bairros com maior concentração de desembarques, apontando regiões estratégicas para alocação de motoristas da Zuber.
- O teste estatístico encontrou diferença estatisticamente significativa ($p < 0.05$) no tempo médio de viagem em dias de chuva, fornecendo embasamento para precificação dinâmica e estimativa de tempo de chegada (ETA).

### 1. Market Share e Participação das Empresas de Táxi
![Top Empresas de Táxi](assets/zuber_top_companies.png)

* **Insight Chave:** A **Flash Cab** lidera isoladamente o volume de mercado com quase **19.600 corridas** registradas no período, quase o dobro do segundo colocado (*Taxi Affiliation Services*). O mercado apresenta forte concentração nas top 3 empresas.

---

### 2. Principais Bairros de Destino em Chicago
![Top Bairros de Destino](assets/zuber_top_neighborhoods.png)

* **Insight Chave:** Os bairros **Loop** e **River North** concentram o maior fluxo de desembarques na cidade (mais de 10.000 e 9.500 viagens diárias, respectivamente), refletindo zonas centrais de negócios, comércio e turismo.

---

### 3. Impacto do Clima na Duração das Corridas (Sábados Chuvosos)
![Impacto do Clima na Duração das Corridas](assets/zuber_weather_duration.png)

* **Hipótese Nula ($H_0$):** A duração média das corridas do *Loop* para o *Aeroporto Internacional O'Hare* não muda em sábados chuvosos.
* **Hipótese Alternativa ($H_1$):** A duração média das corridas muda em sábados chuvosos.
* **Resultado Estatístico:** Aplicou-se o **Teste t de Student para duas amostras independentes** (`scipy.stats.ttest_ind`). O teste apresentou **p-valor < 0.05**, indicando uma diferença estatisticamente significativa no tempo médio de viagem entre dias com clima bom e dias chuvosos (atraso médio estimado de ~6 a 8 minutos). Com base nisso, rejeita-se a hipótese nula neste conjunto de dados.

---

## 🔎 Metodologia & Etapas

1. **Consultas SQL e Extração de Dados:**
   - Agrupamento de corridas por empresa de transporte para identificar os líderes de mercado.
   - Filtragem de bairros de destino mais populares em Chicago.
   - Junção de dados meteorológicos com registros de viagens para análise de impacto do clima.

2. **Análise Exploratória (EDA):**
   - Análise de distribuição dos bairros mais frequentes para desembarque.
   - Comparação da frota e volume de corridas das principais empresas da cidade.

3. **Teste de Hipóteses Estatísticas:**
   - **Hipótese Nula ($H_0$):** A duração média das corridas do Loop para o Aeroporto Internacional O'Hare nos sábados chuvosos é a mesma do que nos sábados com clima bom.
   - **Hipótese Alternativa ($H_1$):** A duração média das corridas nos sábados chuvosos é diferente da duração média nos sábados com clima bom.
   - Aplicação do **Teste T de Student para amostras independentes** (`scipy.stats.ttest_ind`).


---

## ⚠️ Data source / Fonte dos dados — leia antes de executar

> **Os arquivos de dados não estão neste repositório.** Sem eles, o notebook para na primeira leitura de CSV — isso é esperado, não é um erro do seu ambiente.

O notebook `Zuber Chicago.ipynb` lê três arquivos gerados por consultas SQL (extração descrita em *Metodologia & Etapas*), nos caminhos absolutos usados no ambiente original de análise:

| Arquivo esperado | Conteúdo usado pelo notebook | Colunas usadas |
|---|---|---|
| `/datasets/project_sql_result_01.csv` | Corridas por empresa de táxi | `company_name`, `trips_amount` |
| `/datasets/project_sql_result_04.csv` | Média de corridas por bairro de destino | `dropoff_location_name`, `average_trips` |
| `/datasets/project_sql_result_07.csv` | Corridas Loop → O'Hare em sábados, com clima | `start_ts`, `weather_conditions`, `duration_seconds` |

Para reproduzir:

1. Obtenha/extraia os três CSVs acima a partir da fonte SQL do projeto (eles **não** são baixados automaticamente pelo clone nem pelo `pip install`).
2. Coloque-os em `/datasets/` com exatamente esses nomes — ou ajuste os caminhos `pd.read_csv(...)` no notebook para a pasta onde você os salvou (sem alterar a lógica da análise).
3. Só então siga o *How to run / Como Executar* abaixo.

Nenhum dado foi inventado ou substituído nesta documentação: os nomes de arquivos e colunas são os que o próprio notebook referencia. Os gráficos em `assets/` e os resultados citados neste README vêm da execução original com esses arquivos.

---

## 🛠️ Tecnologias Utilizadas
* **Linguagem:** Python
* **Bibliotecas de Análise:** `Pandas`, `NumPy`, `SciPy`
* **Visualização de Dados:** `Matplotlib`, `Seaborn`
* **Ambiente:** Jupyter Notebook

---

## 🚀 How to run / Como Executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/derikpetiz/Zuber-Chicago.git
   cd Zuber-Chicago
   ```
2. Instale as dependências (Python 3.12 recomendado):
   ```bash
   pip install -r requirements.txt
   ```
3. Abra e execute o notebook:
   ```bash
   jupyter notebook "Zuber Chicago.ipynb"
   ```

---

## ⚠️ Limitations / Limitações

- A análise cobre apenas corridas de sábado e um trajeto específico (Loop → O'Hare); o efeito da chuva pode ser diferente em outros dias, horários e rotas.
- O teste t compara médias e assume amostras independentes e aproximadamente normais; ele mostra associação entre chuva e duração, não prova causalidade isolada (tráfego, eventos e demanda também variam em dias chuvosos).
- A classificação do clima é binária (chuvoso vs. bom), sem intensidade da chuva, neve ou vento, o que simplifica o efeito meteorológico real.
- Os dados são de um período específico em Chicago; padrões de mobilidade, preços e concorrência atuais podem ser diferentes.

---

## 👤 Autor

**Derik Petiz** — Cientista de Dados & IA

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Derik_Petiz-blue.svg)](https://www.linkedin.com/in/derikpetiz)
[![GitHub](https://img.shields.io/badge/GitHub-derikpetiz-black.svg)](https://github.com/derikpetiz)
---

## 🧪 Dados de amostra (sintéticos) / Sample data (synthetic)

> **Nota:** Os CSVs em `data/sample/` (`data/sample/project_sql_result_01.csv`, `data/sample/project_sql_result_04.csv` e `data/sample/project_sql_result_07.csv`), gerados por `make_sample_data.py` na raiz do repositório, são **dados sintéticos**. Eles servem apenas para demonstrar o pipeline de análise e **não reproduzem os resultados originais** citados neste README, que vieram da execução com os conjuntos originais. Para experimentar com a amostra, aponte os caminhos `pd.read_csv(...)` do notebook para esses caminhos relativos em `data/sample/`.
