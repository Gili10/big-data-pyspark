import sys

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def main(csv_path):
    spark = (
        SparkSession.builder
        .appName("BigData-Pratica01-SomaIDs")
        .getOrCreate()
    )

    reviews = spark.read.csv(
        csv_path,
        header=True,
        inferSchema=True,
    )

    result = (
        reviews
        .filter(F.lower(F.trim(F.col("sentiment"))).isin("neg", "negative", "negativo"))
        .agg(F.sum(F.col("id")).alias("soma_ids"))
        .collect()[0]["soma_ids"]
    )

    print(f"Somatorio dos ids negativos: {result}")
    spark.stop()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: spark-submit pratica01.py <caminho-do-csv>")
    main(sys.argv[1])
