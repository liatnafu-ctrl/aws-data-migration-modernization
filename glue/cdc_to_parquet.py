# Reconstructed template. Validate column order against actual Redshift staging DDL before use.
import sys
from awsglue.utils import getResolvedOptions
from pyspark.sql import SparkSession, functions as F
args = getResolvedOptions(sys.argv,['CDC_INPUT','CDC_OUTPUT'])
spark = SparkSession.builder.getOrCreate()
schema = 'operation string, customer_id int, first_name string, last_name string, email string, city string, state string, created_date timestamp, last_modified_date timestamp, event_sequence string'
df = spark.read.option('mode','FAILFAST').schema(schema).csv(args['CDC_INPUT'])
if df.filter(F.col('operation').isNull() | ~F.col('operation').isin('I','U','D') | F.col('customer_id').isNull() | F.col('event_sequence').isNull() | ~F.col('event_sequence').rlike('^[0-9]{35}$')).limit(1).count():
    raise ValueError('Invalid CDC record')
df = df.withColumn('etl_loaded_at',F.current_timestamp()).withColumn('source_file',F.input_file_name())
df.write.mode('overwrite').parquet(args['CDC_OUTPUT'])
