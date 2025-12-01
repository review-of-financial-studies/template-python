import polars as pl

unemployment_rate = pl.read_parquet("data/raw/unemployment_rate.parquet")
cpi = pl.read_parquet("data/raw/cpi.parquet")

macro_data = unemployment_rate.join(cpi, on="date", how="inner")

macro_data = macro_data.with_columns(
    pl.col("date").str.to_date("%Y-%m-%d").alias("date")
).sort("date")

macro_data = (
    macro_data.with_columns(
        pl.col("date").dt.offset_by("-12mo").alias("date_12mo_ago")
    )
    .join(
        macro_data.select(["date", "cpi"]).rename(
            {"cpi": "cpi_12mo_ago", "date": "date_12mo_ago"}
        ),
        on="date_12mo_ago",
        how="left",
    )
    .with_columns(
        (
            (pl.col("cpi") - pl.col("cpi_12mo_ago"))
            / pl.col("cpi_12mo_ago")
            * 100
        ).alias("inflation")
    )
    .drop_nulls(subset=["inflation", "unemployment_rate"])
    .filter(pl.col("date") >= pl.date(1970, 1, 1))
    .select(["date", "unemployment_rate", "inflation"])
)

macro_data.write_parquet("data/analysis/macro_data.parquet")
