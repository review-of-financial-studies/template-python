import polars as pl

unemployment_rate = pl.read_parquet("data/raw/unemployment_rate.parquet")
cpi = pl.read_parquet("data/raw/cpi.parquet")

macro_data = unemployment_rate.join(cpi, on="date", how="inner")

macro_data = (
    macro_data.with_columns(pl.col("date").str.to_date("%Y-%m-%d").alias("date"))
    .sort("date")
    .with_columns(
        (
            (pl.col("cpi") - pl.col("cpi").shift(12)) / pl.col("cpi").shift(12) * 100
        ).alias("inflation")
    )
    .drop_nulls(subset=["inflation", "unemployment_rate"])
    .filter(pl.col("date") >= pl.date(1970, 1, 1))
    .select(["date", "unemployment_rate", "inflation"])
)

macro_data.write_parquet("data/analysis/macro_data.parquet")
