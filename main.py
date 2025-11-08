from pyspark.sql import SparkSession
from pyspark.sql.functions import regexp_replace
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, DateType
from pyspark.sql.functions import udf
from config.config import configuration
from udf_utils import *
def udfs_define():
    return {
        'extarct_file_name_udf':udf(extarct_file_name,StringType()),
        'extract_position_udf':udf(extract_position,StringType()),
        'extract_classcode_udf':udf(extract_classcode,StringType()),
        'extract_salary_udf':udf(extract_salary,StructType([
            StructField('salary_start', DoubleType(), True),
            StructField('salary_end', DoubleType(), True)])),
        'extract_start_date_udf':udf(extract_start_date,DateType()),
        'extract_end_date_udf':udf(extract_end_date,DateType()),
        'extract_req_udf':udf(extract_req,StringType()),
        'extract_notes_udf':udf(extract_notes,StringType()),
        'extract_duties_udf':udf(extract_duties,StringType()),
        'extract_selection_udf':udf(extract_selection,StringType()),
        'extract_experience_length_udf':udf(extract_experience_length,StringType()),
        'extract_job_type_udf':udf(extract_job_type,StringType()),
        'extract_education_length_udf':udf(extract_education_length,StringType()),
        'extract_school_type_udf':udf(extract_school_type,StringType()),
        'extract_application_location_udf':udf(extract_application_location,StringType())
    }




if __name__ == '__main__':
    spark = (SparkSession.builder.appName("MyApp")
             .config('spark.jars.packages', 'org.apache.hadoop:hadoop-aws:3.3.4,'
                                            'com.amazonaws:aws-java-sdk:1.11.469')

             .config('spark.hadoop.fs.s3a.impl', 'org.apache.hadoop.fs.s3a.S3AFileSystem')
             .config('spark.hadoop.fs.s3a.access.key', configuration.get('AWS_ACCESS_KEY'))
             .config('spark.hadoop.fs.s3a.secret.key', configuration.get('AWS_SECRET_KEY'))
             .config('spark.hadoop.fs.s3a.aws.credentials.provider',
                     'org.apache.hadoop.fs.s3a.SimpleAWSCredentials Provider')
             .getOrCreate()

             )

    csv_input="file:///home/elhathat/Documents/hatdata/AutoFormation/Data Engineering projects/Unstructured_data_streaming/input/csv-input"
    json_input="file:///home/elhathat/Documents/hatdata/AutoFormation/Data Engineering projects/Unstructured_data_streaming/input/json-input"
    video_input="file:///home/elhathat/Documents/hatdata/AutoFormation/Data Engineering projects/Unstructured_data_streaming/input/video-input"
    image_input="file:///home/elhathat/Documents/hatdata/AutoFormation/Data Engineering projects/Unstructured_data_streaming/input/image-input"
    text_input="file:///home/elhathat/Documents/hatdata/AutoFormation/Data Engineering projects/Unstructured_data_streaming/input/text-input"
    pdf_input="file:///home/elhathat/Documents/hatdata/AutoFormation/Data Engineering projects/Unstructured_data_streaming/input/pdf-input"



data_schema=StructType([
StructField('file_name', StringType(), True),
StructField('position', StringType(), True),
StructField('classcode', StringType(), True),
StructField('salary_start', DoubleType(), True),
StructField('salary_end', DoubleType(), True),
StructField('start_date', DateType(), True),
StructField('end_date', DateType(), True),
StructField('req', StringType(), True),
StructField('notes', StringType(), True),
StructField('duties', StringType(), True),
StructField('selection', StringType(), True),
StructField('experience_length', StringType(), True),
StructField('job_type', StringType(), True),
StructField('education_length', StringType(), True),
StructField('school_type', StringType(), True),
StructField('application_location', StringType(), True)
])

udfs=udfs_define()


# job_bulletins_df = job_bulletins_df.withColumn(
#     'value',
#     regexp_replace('value', r'\n', '')
# )

job_bulletins_df=(spark.readStream.format("text").option("wholeText","True").load(text_input))

job_bulletins_df = job_bulletins_df.withColumn('file_name',regexp_replace(udfs['extarct_file_name_udf']('value'), r'\r', ''))
job_bulletins_df = job_bulletins_df.withColumn('position',udfs['extract_position_udf']('value'))
job_bulletins_df = job_bulletins_df.withColumn('start_date',udfs['extract_start_date_udf']('value'))
job_bulletins_df = job_bulletins_df.withColumn('end_date',udfs['extract_end_date_udf']('value'))
job_bulletins_df=job_bulletins_df.withColumn('req',udfs['extract_req_udf']('value'))
job_bulletins_df=job_bulletins_df.withColumn('notes',udfs['extract_notes_udf']('value'))
job_bulletins_df=job_bulletins_df.withColumn('duties',udfs['extract_duties_udf']('value'))
job_bulletins_df=job_bulletins_df.withColumn('selection',udfs['extract_selection_udf']('value'))
job_bulletins_df=job_bulletins_df.withColumn('experience_length',udfs['extract_experience_length_udf']('value'))
job_bulletins_df=job_bulletins_df.withColumn('job_type',udfs['extract_job_type_udf']('value'))
job_bulletins_df=job_bulletins_df.withColumn('education_length',udfs['extract_education_length_udf']('value'))
job_bulletins_df=job_bulletins_df.withColumn('school_type',udfs['extract_school_type_udf']('value'))
job_bulletins_df=job_bulletins_df.withColumn('application_location',udfs['extract_application_location_udf']('value'))


jdf=job_bulletins_df.select('file_name','position','start_date','end_date')
query=job_bulletins_df.writeStream.format('console').option('truncate',False).outputMode('append').start()
query.awaitTermination()