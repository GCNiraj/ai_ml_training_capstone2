import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import when, col
from pyspark.ml.feature import Imputer, VectorAssembler
from pyspark.ml.classification import DecisionTreeClassifier
from pyspark.ml import Pipeline
from pyspark.ml.evaluation import MulticlassClassificationEvaluator
 
spark = SparkSession.builder.appName("spark-diabetes-session").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")
 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
 
data_path = os.path.join(BASE_DIR, "data", "diabetes.csv")
 
df = spark.read.csv(data_path, header=True, inferSchema=True)
 
missing_cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
for c in missing_cols:
    df = df.withColumn(c, when(col(c) == 0, None).otherwise(col(c)))
 
imputer = Imputer(
    inputCols=missing_cols,
    outputCols=missing_cols
).setStrategy("median")
 
df = imputer.fit(df).transform(df)
 
feature_cols = [
    "Pregnancies", "Glucose", "BloodPressure", "SkinThickness",
    "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"
]
 
assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
 
classifier = DecisionTreeClassifier(labelCol="Outcome", featuresCol="features")
 
pipeline = Pipeline(stages=[assembler, classifier])
 
train_df, test_df = df.randomSplit([0.8, 0.2], seed=1)
 
model = pipeline.fit(train_df)
 
predictions = model.transform(test_df)
 
evaluator = MulticlassClassificationEvaluator(labelCol="Outcome",predictionCol="prediction",metricName="accuracy")
 
print("Accuracy:", evaluator.evaluate(predictions))
 
model_path = os.path.join(BASE_DIR, "model", "spark_model")
os.makedirs(model_path, exist_ok=True)
model.write().overwrite().save(model_path)
 
spark.stop()