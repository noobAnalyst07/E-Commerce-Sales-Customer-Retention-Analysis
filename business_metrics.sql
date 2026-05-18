-- ====================================================
-- E-COMMERCE SALES & CUSTOMER RETENTION ANALYSIS
-- ====================================================

-- 1. Total Revenue and Order Count per Month
SELECT 
    DATE_FORMAT(order_date, '%Y-%m') AS Order_Month,
    COUNT(order_id) AS Total_Orders,
    ROUND(SUM(sales_amount), 2) AS Total_Revenue
FROM 
    cleaned_sales_data
WHERE 
    order_status = 'Completed'
GROUP BY 
    Order_Month
ORDER BY 
    Order_Month ASC;

-- 2. Identify Repeat Customers (Customers with more than 1 order)
WITH CustomerOrderCount AS (
    SELECT 
        customer_id, 
        COUNT(order_id) AS total_purchases
    FROM 
        cleaned_sales_data
    WHERE 
        order_status = 'Completed'
    GROUP BY 
        customer_id
)
SELECT 
    customer_id, 
    total_purchases
FROM 
    CustomerOrderCount
WHERE 
    total_purchases > 1
ORDER BY 
    total_purchases DESC;

-- 3. Category with the Highest Return Rate
SELECT 
    product_category,
    COUNT(CASE WHEN order_status = 'Returned' THEN 1 END) AS Total_Returns,
    COUNT(order_id) AS Total_Orders,
    ROUND((COUNT(CASE WHEN order_status = 'Returned' THEN 1 END) / COUNT(order_id)) * 100, 2) AS Return_Rate_Percentage
FROM 
    cleaned_sales_data
GROUP BY 
    product_category
ORDER BY 
    Return_Rate_Percentage DESC;
