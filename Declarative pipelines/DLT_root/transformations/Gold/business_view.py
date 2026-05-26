import dlt
from pyspark.sql.functions import *

# @dlt.table(
#     name="business_sales"
# )

# def business_sales():
#     df_fact=spark.read.table("fact_sales")
#     df_dimcust=spark.read.table("dim_customer")
#     df_dim_prod=spark.read.table("dim_products")
# df_join = (
#     df_fact
#         .join(df_dimcust, df_fact.customer_id == df_dimcust.customer_id, "inner")
#         .join(df_dim_prod, df_fact.product_id == df_dim_prod.product_id, "inner")
# )


# df_prun = df_join.select("region","category","total_amount")

# df_agg=df_prun.groupBy("region","category").agg(sum("total_amount").alias("total_revenue"))

#        return df_agg
    

@dlt.table(name="business_sales")
def business_sales():
    df_fact = spark.read.table("fact_sales")
    df_dimcust = spark.read.table("dim_customer")
    df_dim_prod = spark.read.table("dim_products")

    df_join = (
        df_fact
            .join(df_dimcust, "customer_id", "inner")
            .join(df_dim_prod, "product_id", "inner")
    )

    return (
        df_join
            .groupBy("region", "category")
            .agg(sum("total_amount").alias("total_revenue"))
    )
