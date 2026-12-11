# Projetos Big Data com PySpark — Nota Máxima 100/100

![Banner do projeto Big Data com PySpark](imagens/banner-bigdata.png)

Projeto acadêmico desenvolvido na disciplina de Projetos Big Data da UNINTER, utilizando PySpark para processamento distribuído de dados.

**Aluno:** Giliard Gomes Martins — RU4410793  
**Instituição:** UNINTER  
**Ano:** 2024  
**Nota:** 100/100

## Objetivo

Aplicar conceitos de Big Data e processamento distribuído para analisar avaliações negativas do dataset `imdb-reviews-pt-br.csv`.

## Dataset

O projeto utiliza o dataset `imdb-reviews-pt-br.csv`, contendo avaliações de filmes em português e inglês e seus respectivos sentimentos.

## Tecnologias

- Python
- Apache Spark
- PySpark
- Hadoop
- Google Colab
- Pandas

## Práticas

### Prática 01 — Somatório dos IDs

Filtra as avaliações classificadas como negativas e calcula a soma dos valores da coluna `id`.

**Resultado:** `459.568.555`

### Prática 02 — Diferença de palavras

Conta todas as palavras das avaliações negativas nos textos em português e inglês e calcula a diferença entre os totais.

**Resultado:** `54.949 palavras a mais em português`

## Metodologia

1. Carregar o arquivo CSV em um `SparkSession`.
2. Filtrar os registros cujo sentimento seja negativo.
3. Aplicar transformações Spark por meio de DataFrames e funções SQL.
4. Contar palavras ou somar IDs conforme a prática.
5. Converter os resultados para saída legível no terminal.

## Estrutura

```text
big-data-pyspark/
├── README.md
├── relatorio.pdf
├── pratica01.py
├── pratica02.py
├── imagens/
│   └── banner-bigdata.png
└── .gitignore
```

## Execução

Instale o PySpark e execute os scripts informando o caminho do CSV:

```bash
pip install pyspark

spark-submit pratica01.py imdb-reviews-pt-br.csv
spark-submit pratica02.py imdb-reviews-pt-br.csv
```

Também é possível executar os scripts diretamente em um ambiente com PySpark configurado.

## Evidências

- Código da Prática 01: `pratica01.py`
- Código da Prática 02: `pratica02.py`
- Relatório acadêmico: `relatorio.pdf`

## Conclusão

O projeto demonstrou a utilização prática de PySpark para análise de dados, filtragem de registros, agregações e contagem de palavras em um conjunto de avaliações. O trabalho foi concluído com nota máxima: **100/100**.
