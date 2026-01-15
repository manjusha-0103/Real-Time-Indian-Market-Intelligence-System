import pandas as pd
import pyarrow.parquet as pq
import pyarrow as pa

def store_parquet(tweets, path="data/tweets.parquet"):
    df = pd.DataFrame(tweets)
    table = pa.Table.from_pandas(df)
    pq.write_table(table, path)
