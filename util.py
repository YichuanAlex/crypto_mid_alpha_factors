import polars as pl
import datetime
from typing import Callable

def bin_df(df: pl.DataFrame, bin_time: datetime.time, ts_col: str, output_col: str) -> pl.DataFrame:
    bin_time_micro = bin_time.hour * 60 * 60 * 1000 * 1000 + bin_time.minute * 60 * 1000 * 1000 + bin_time.second * 1000 * 1000 + bin_time.microsecond * 1000
    return (df.with_columns([(pl.col(ts_col)/bin_time_micro).cast(pl.Int64).alias(f"{output_col}_id")])
            .with_columns([pl.col(ts_col).min().over(f"{output_col}_id").alias(f"{output_col}_start_time"),
                        pl.col(ts_col).max().over(f"{output_col}_id").alias(f"{output_col}_end_time")])
        )

def map_df(df: pl.DataFrame, f_list: list[Callable[[pl.DataFrame], tuple[pl.DataFrame, str]]], carry_cols: list[str], **kwargs):
    names = []
    for f in f_list:
        df, name = f(df, **kwargs)
        names.append(name)
    
    df = df.select(carry_cols + names).unique()
    return df, names