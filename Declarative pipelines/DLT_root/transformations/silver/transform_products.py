import dlt
from pyspark.sql.functions import *

@dlt.view(
    name="products_stg_transform"
)
def products_stg_transform():
    df=spark.readStream.table("products_stg")
    df=df.withColumn("price",col("price").cast("Integer"))
    return df

# @dlt.table(
#     name="sales_enr"
# )    

dlt.create_streaming_table(
    name="products_enr"
)

dlt.create_auto_cdc_flow(
    target="products_enr",
    source="products_stg_transform",
    keys=["product_id"],
    sequence_by="last_updated",
    ignore_null_updates=False,
    apply_as_deletes=None,
    apply_as_truncates=None,
    column_list=None,
    except_column_list=None,
    stored_as_scd_type=1,
    track_history_column_list=None,
    track_history_except_column_list=None

)