import polars as pl

unemployment_rate = (
    pl.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE")
    .rename({"observation_date": "date", "UNRATE": "unemployment_rate"})
    .filter(pl.col("date").is_not_null())
    .unique(subset=["date"])
    .sort("date")
)
unemployment_rate.write_parquet("data/raw/unemployment_rate.parquet")

cpi = (
    pl.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL")
    .rename({"observation_date": "date", "CPIAUCSL": "cpi"})
    .filter(pl.col("date").is_not_null())
    .unique(subset=["date"])
    .sort("date")
)
cpi.write_parquet("data/raw/cpi.parquet")
