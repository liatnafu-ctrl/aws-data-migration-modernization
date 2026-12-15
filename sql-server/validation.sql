-- Reconstructed read-only source validation
USE RetailSalesDB;
SELECT 'Customers' AS table_name, COUNT_BIG(*) AS row_count FROM dbo.Customers
UNION ALL SELECT 'Orders', COUNT_BIG(*) FROM dbo.Orders
UNION ALL SELECT 'OrderDetails', COUNT_BIG(*) FROM dbo.OrderDetails
UNION ALL SELECT 'Inventory', COUNT_BIG(*) FROM dbo.Inventory
UNION ALL SELECT 'Payments', COUNT_BIG(*) FROM dbo.Payments
UNION ALL SELECT 'Products', COUNT_BIG(*) FROM dbo.Products
UNION ALL SELECT 'Stores', COUNT_BIG(*) FROM dbo.Stores
UNION ALL SELECT 'Suppliers', COUNT_BIG(*) FROM dbo.Suppliers;
SELECT name,is_cdc_enabled FROM sys.databases WHERE name='RetailSalesDB';
SELECT name,is_tracked_by_cdc FROM sys.tables;
