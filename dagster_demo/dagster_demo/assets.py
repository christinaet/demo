from dagster import AssetExecutionContext
from dagster_dbt import DbtCliResource, dbt_assets

from .project import dbt_demo_project

import pandas as pd
from dagster import asset
from dagster_duckdb import DuckDBResource

from dagster import AssetSpec


@dbt_assets(manifest=dbt_demo_project.manifest_path)
def dbt_demo_dbt_assets(context: AssetExecutionContext, dbt: DbtCliResource):
    yield from dbt.cli(["build"], context=context).stream()


# Materialize tables in DuckDB
@asset(group_name="DuckDB")
def customer_dataset_from_resource(duckdb: DuckDBResource) -> None:
    customer_df = pd.read_csv("~/demo/customer_profile_dataset.csv")
    with duckdb.get_connection() as conn:
        conn.execute(f"CREATE TABLE IF NOT EXISTS customer_dataset_from_resource AS SELECT * FROM customer_df")


@asset(group_name="DuckDB")
def customer_dataset_from_io() -> pd.DataFrame:
    return pd.read_csv(
        "~/demo/customer_profile_dataset.csv"
    )


# Make Dagster aware of existing tables in DuckDB
customer_dataset = AssetSpec(key="customer_profile")
product_dataset = AssetSpec(key="product")
purchase_dataset = AssetSpec(key="purchase_history")