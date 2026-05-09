import pandas as pd
from pathlib import Path

RAW_DATA_PATH = Path("data/raw")
PROCESSED_DATA_PATH = Path("data/processed")
PROCESSED_DATA_PATH.mkdir(parents=True, exist_ok=True)

def load_raw_data():
    orders = pd.read_csv(RAW_DATA_PATH / "orders.csv")
    shipments = pd.read_csv(RAW_DATA_PATH / "shipments.csv")
    products = pd.read_csv(RAW_DATA_PATH / "products.csv")
    suppliers = pd.read_csv(RAW_DATA_PATH / "suppliers.csv")
    warehouses = pd.read_csv(RAW_DATA_PATH / "warehouses.csv")
    inventory = pd.read_csv(RAW_DATA_PATH / "inventory.csv")

    return orders, shipments, products, suppliers, warehouses, inventory

def transform_orders(orders, shipments, products, suppliers, warehouses):
    orders["order_date"] = pd.to_datetime(orders["order_date"])
    orders["expected_delivery_date"] = pd.to_datetime(
        orders["expected_delivery_date"]
    )

    df = orders.merge(shipments, on="order_id", how="left")
    df = df.merge(products, on="product_id", how="left")
    df = df.merge(suppliers, on="supplier_id", how="left")
    df = df.merge(warehouses, on="warehouse_id", how="left")

    df["actual_delivery_date"] = (
        df["expected_delivery_date"] + pd.to_timedelta(df["delay_days"], unit="D")
    )

    df["is_delayed"] = df["delay_days"].apply(lambda x: True if x > 0 else False)
    df["order_value"] = df["quantity"] * df["unit_cost"]
    df["total_logistics_cost"] = df["order_value"] + df["shipping_cost"]

    df["delivery_status"] = df["delay_days"].apply(
        lambda x: "Delayed" if x > 0 else "On Time"
    )

    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)

    return df

def transform_inventory(inventory, products, warehouses):
    df = inventory.merge(products, on="product_id", how="left")
    df = df.merge(warehouses, on="warehouse_id", how="left")

    df["inventory_value"] = df["stock_quantity"] * df["unit_cost"]

    df["stock_status"] = df.apply(
        lambda row: "Low Stock"
        if row["stock_quantity"] <= row["reorder_level"]
        else "Healthy Stock",
        axis=1
    )

    df["warehouse_utilization_pct"] = round(
        (df["stock_quantity"] / df["capacity"]) * 100,
        2
    )

    return df

def create_supplier_performance(order_data):
    supplier_performance = (
        order_data
        .groupby(["supplier_id", "supplier_name", "country", "risk_level"])
        .agg(
            total_orders=("order_id", "count"),
            delayed_orders=("is_delayed", "sum"),
            avg_delay_days=("delay_days", "mean"),
            total_order_value=("order_value", "sum"),
            avg_shipping_cost=("shipping_cost", "mean")
        )
        .reset_index()
    )

    supplier_performance["delay_rate_pct"] = round(
        (supplier_performance["delayed_orders"] / supplier_performance["total_orders"]) * 100,
        2
    )

    return supplier_performance

def main():
    orders, shipments, products, suppliers, warehouses, inventory = load_raw_data()

    order_data = transform_orders(
        orders,
        shipments,
        products,
        suppliers,
        warehouses
    )

    inventory_data = transform_inventory(
        inventory,
        products,
        warehouses
    )

    supplier_performance = create_supplier_performance(order_data)

    order_data.to_csv(PROCESSED_DATA_PATH / "fact_orders.csv", index=False)
    inventory_data.to_csv(PROCESSED_DATA_PATH / "inventory_summary.csv", index=False)
    supplier_performance.to_csv(PROCESSED_DATA_PATH / "supplier_performance.csv", index=False)

    print("Transformed supply chain datasets created successfully.")

if __name__ == "__main__":
    main()