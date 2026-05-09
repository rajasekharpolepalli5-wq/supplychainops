import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

RAW_DATA_PATH = Path("data/raw")
RAW_DATA_PATH.mkdir(parents=True, exist_ok=True)

random.seed(42)

def generate_suppliers():
    suppliers = [
        [1, "Midwest Parts Co", "USA", "High"],
        [2, "Global Auto Supplies", "Mexico", "Medium"],
        [3, "Precision Components Ltd", "India", "High"],
        [4, "Northline Manufacturing", "USA", "Low"],
        [5, "FastTrack Industrial", "Canada", "Medium"]
    ]
    df = pd.DataFrame(suppliers, columns=["supplier_id", "supplier_name", "country", "risk_level"])
    df.to_csv(RAW_DATA_PATH / "suppliers.csv", index=False)

def generate_products():
    products = [
        [101, "Engine Filter", "Automotive", 25],
        [102, "Fuel Pump", "Automotive", 140],
        [103, "Battery Unit", "Electrical", 220],
        [104, "Sensor Module", "Electronics", 95],
        [105, "Cooling Fan", "Mechanical", 75]
    ]
    df = pd.DataFrame(products, columns=["product_id", "product_name", "category", "unit_cost"])
    df.to_csv(RAW_DATA_PATH / "products.csv", index=False)

def generate_warehouses():
    warehouses = [
        [1, "Columbus Warehouse", "Indiana", 10000],
        [2, "Chicago Distribution Center", "Illinois", 15000],
        [3, "Milwaukee Storage Hub", "Wisconsin", 8000]
    ]
    df = pd.DataFrame(warehouses, columns=["warehouse_id", "warehouse_name", "state", "capacity"])
    df.to_csv(RAW_DATA_PATH / "warehouses.csv", index=False)

def generate_orders(num_orders=500):
    orders = []
    start_date = datetime(2026, 1, 1)

    for order_id in range(1, num_orders + 1):
        product_id = random.choice([101, 102, 103, 104, 105])
        supplier_id = random.choice([1, 2, 3, 4, 5])
        warehouse_id = random.choice([1, 2, 3])
        quantity = random.randint(10, 300)
        order_date = start_date + timedelta(days=random.randint(0, 120))
        expected_delivery_date = order_date + timedelta(days=random.randint(3, 12))

        orders.append([
            order_id,
            product_id,
            supplier_id,
            warehouse_id,
            quantity,
            order_date.date(),
            expected_delivery_date.date()
        ])

    df = pd.DataFrame(
        orders,
        columns=[
            "order_id",
            "product_id",
            "supplier_id",
            "warehouse_id",
            "quantity",
            "order_date",
            "expected_delivery_date"
        ]
    )
    df.to_csv(RAW_DATA_PATH / "orders.csv", index=False)

def generate_shipments(num_shipments=500):
    shipments = []

    for shipment_id in range(1, num_shipments + 1):
        order_id = shipment_id
        delay_days = random.choice([0, 0, 0, 1, 2, 3, 5, 7])
        shipping_cost = round(random.uniform(50, 900), 2)
        carrier = random.choice(["FedEx", "UPS", "DHL", "XPO Logistics"])

        shipments.append([
            shipment_id,
            order_id,
            delay_days,
            shipping_cost,
            carrier
        ])

    df = pd.DataFrame(
        shipments,
        columns=[
            "shipment_id",
            "order_id",
            "delay_days",
            "shipping_cost",
            "carrier"
        ]
    )
    df.to_csv(RAW_DATA_PATH / "shipments.csv", index=False)

def generate_inventory():
    inventory = []

    for warehouse_id in [1, 2, 3]:
        for product_id in [101, 102, 103, 104, 105]:
            stock_quantity = random.randint(100, 2500)
            reorder_level = random.randint(200, 700)

            inventory.append([
                warehouse_id,
                product_id,
                stock_quantity,
                reorder_level
            ])

    df = pd.DataFrame(
        inventory,
        columns=[
            "warehouse_id",
            "product_id",
            "stock_quantity",
            "reorder_level"
        ]
    )
    df.to_csv(RAW_DATA_PATH / "inventory.csv", index=False)

def main():
    generate_suppliers()
    generate_products()
    generate_warehouses()
    generate_orders()
    generate_shipments()
    generate_inventory()
    print("Raw supply chain datasets generated successfully.")

if __name__ == "__main__":
    main()