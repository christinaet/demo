from dagster import Definitions
from dagster_dbt import DbtCliResource
from .assets import dbt_demo_dbt_assets, customer_dataset_from_resource, customer_dataset_from_io, customer_dataset, product_dataset, purchase_dataset
from .project import dbt_demo_project
from .schedules import schedules

from dagster_duckdb import DuckDBResource
from dagster_duckdb_pandas import DuckDBPandasIOManager

defs = Definitions(
    assets=[dbt_demo_dbt_assets, customer_dataset_from_resource, customer_dataset_from_io, customer_dataset, product_dataset, purchase_dataset],
    schedules=schedules,
    resources={
        "dbt": DbtCliResource(project_dir=dbt_demo_project),
        "duckdb": DuckDBResource(
            database="~/demo/mydb.db",
        ),
        "io_manager": DuckDBPandasIOManager(
            database="~/demo/mydb.db"
        )
    },
)