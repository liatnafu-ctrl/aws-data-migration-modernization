# Reconstructed from demonstrated transformation; not the original script.
import sys
from awsglue.utils import getResolvedOptions
from pyspark.sql import SparkSession, functions as F
args = getResolvedOptions(sys.argv, ['BUCKET'])
spark = SparkSession.builder.getOrCreate()
for table in ['Customers','Orders','OrderDetails','Inventory','Payments','Products','Stores','Suppliers']:
    root = 's3://' + args['BUCKET']
    df = spark.read.option('header','false').option('inferSchema','true').csv(f'{root}/dms-raw/dbo/{table}/')
    df = df.withColumn('etl_loaded_at', F.current_timestamp()).withColumn('source_file', F.input_file_name())
    print(table, df.count())
    df.write.mode('overwrite').parquet(f'{root}/glue-transformed/{table}/')
