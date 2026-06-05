from pyspark.sql import SparkSession
from pyspark.ml import PipelineModel
import os
 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "spark_model")
 
spark = SparkSession.builder \
    .appName("diabetes-predict") \
    .getOrCreate()
 
model = PipelineModel.load(MODEL_PATH)

def predict(data: dict):
    df = spark.createDataFrame([data])
    prediction = model.transform(df)
    return int(prediction.select("prediction").collect()[0][0])