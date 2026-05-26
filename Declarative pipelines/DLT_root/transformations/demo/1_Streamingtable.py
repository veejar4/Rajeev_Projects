# #creating streaming table
# import dlt
# @dlt.table(
#     name="first_streaming_table"
# )

# def first_streaming_table():
#     df=spark.readStream.table("dltrajeev.source.orders")
#     return df

# @dlt.table(
#     name="first_mat_view"
# )

# def first_mat_view():
#     df=spark.read.table("dltrajeev.source.orders")
#     return df    
