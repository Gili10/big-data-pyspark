import re
import sys

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def count_words(column_name):
    text = F.trim(F.col(column_name))
    split_words = F.split(text, r"\s+")
    return F.sum(
        F.when(text.isNull() | (text == ""), F.lit(0)).otherwise(
            F.size(split_words)
        )
    )


def main(csv_path):
    spark = (
        SparkSession.builder
        .appName("BigData-Pratica02-DiferencaPalavras")
        .getOrCreate()
    )

    reviews = spark.read.csv(
        csv_path,
        header=True,
        inferSchema=True,
    )

    negatives = reviews.filter(
        F.lower(F.trim(F.col("sentiment"))).isin("neg", "negative", "negativo")
    )

    totals = negatives.agg(
        F.coalesce(count_words("text_pt"), F.lit(0)).alias("palavras_pt"),
        F.coalesce(count_words("text_en"), F.lit(0)).alias("palavras_en"),
    ).collect()[0]

    words_pt = totals["palavras_pt"]
    words_en = totals["palavras_en"]
    difference = words_pt - words_en

    print(f"Palavras negativas em portugues: {words_pt}")
    print(f"Palavras negativas em ingles: {words_en}")
    print(f"Diferenca (portugues - ingles): {difference}")
    spark.stop()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: spark-submit pratica02.py <caminho-do-csv>")
    main(sys.argv[1])
