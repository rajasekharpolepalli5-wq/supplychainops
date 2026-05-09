-- 1. Total orders, revenue, and logistics cost
SELECT
    COUNT(order_id) AS total_orders,
    ROUND(SUM(order_value), 2) AS total_order_value,
    ROUND(SUM(shipping_cost), 2) AS total_shipping_cost,
    ROUND(SUM(total_logistics_cost), 2) AS total_logistics_cost
FROM fact_orders;


-- 2. Shipment delay rate
SELECT
    delivery_status,
    COUNT(*) AS total_shipments,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS percentage
FROM fact_orders
GROUP BY delivery_status;


-- 3. Supplier performance
SELECT
    supplier_name,
    country,
    risk_level,
    total_orders,
    delayed_orders,
    delay_rate_pct,
    ROUND(total_order_value, 2) AS total_order_value
FROM supplier_performance
ORDER BY delay_rate_pct DESC;


-- 4. Monthly order value trend
SELECT
    order_month,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(order_value), 2) AS monthly_order_value
FROM fact_orders
GROUP BY order_month
ORDER BY order_month;


-- 5. Warehouse inventory health
SELECT
    warehouse_name,
    product_name,
    stock_quantity,
    reorder_level,
    stock_status,
    warehouse_utilization_pct,
    ROUND(inventory_value, 2) AS inventory_value
FROM inventory_summary
ORDER BY warehouse_name, stock_status;


-- 6. Carrier delay analysis
SELECT
    carrier,
    COUNT(order_id) AS total_shipments,
    SUM(CASE WHEN is_delayed = TRUE THEN 1 ELSE 0 END) AS delayed_shipments,
    ROUND(AVG(delay_days), 2) AS avg_delay_days,
    ROUND(AVG(shipping_cost), 2) AS avg_shipping_cost
FROM fact_orders
GROUP BY carrier
ORDER BY avg_delay_days DESC;