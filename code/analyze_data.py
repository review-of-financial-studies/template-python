import polars as pl
import pyfixest as pf
from plotnine import (
    aes,
    element_rect,
    geom_point,
    geom_smooth,
    ggplot,
    labs,
    theme,
    theme_minimal,
)

macro_data = pl.read_parquet("data/analysis/macro_data.parquet")

plot = (
    ggplot(macro_data, aes(x="inflation", y="unemployment_rate"))
    + geom_point(color="blue", size=1.5, alpha=0.6)
    + geom_smooth(method="lm", color="red", size=1)
    + labs(
        x="Inflation, y/y (%)",
        y="Unemployment rate (%)",
        title="Scatterplot of Unemployment vs. Inflation with Fitted Line",
    )
    + theme_minimal()
    + theme(
        panel_background=element_rect(fill="white"),
        plot_background=element_rect(fill="white"),
    )
)

plot.save(
    "results/figures/unemployment_inflation.png", width=14, height=8, dpi=100
)

model = pf.feols("unemployment_rate ~ inflation", data=macro_data)

# Export HTML table for simplicity
html_table = pf.etable([model]).as_raw_html()
with open("results/tables/phillips_regression.html", "w") as f:
    f.write(html_table)

# See vignette for publication-ready latex tables:
# https://py-econometrics.github.io/pyfixest/table-layout.html#publication-ready-latex-tables
