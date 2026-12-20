from extract import extract_data
from validation import validate_data
from transform import transform_data
from load import load_data
from pyspark.sql import SparkSession

def main():
    # khởi tạo SparkSession
    spark = (
        SparkSession.builder
        .appName("Spark Week 4 Project")
        .master("local[*]")
        .getOrCreate()
    )
    data = extract_data(spark)

    validate_data(data)

    transformed_data = transform_data(data)

    load_data(transformed_data)

    spark.stop()
    
if __name__ == "__main__":
    main()