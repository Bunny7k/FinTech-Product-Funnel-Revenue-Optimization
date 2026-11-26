-- SQL Server starter query. Import Orders.csv and OrderStatusLog.csv into tables of the same names.
-- All records are SYNTHETIC; this query reports observed counts within the simulation.
WITH OrderProgress AS (
    SELECT o.OrderID, o.OrderDate, o.CompanyID, o.CurrentStatus,
           MAX(l.StatusLevel) AS MaxStatusLevel
    FROM Orders o
    LEFT JOIN OrderStatusLog l ON o.OrderID = l.OrderID
    GROUP BY o.OrderID, o.OrderDate, o.CompanyID, o.CurrentStatus
)
SELECT MaxStatusLevel, COUNT(*) AS OrdersStoppedAtStage
FROM OrderProgress
GROUP BY MaxStatusLevel
ORDER BY MaxStatusLevel;

-- Funnel counts (orders that reached each stage, not just stopped there):
WITH OrderProgress AS (
    SELECT o.OrderID, MAX(l.StatusLevel) AS MaxStatusLevel
    FROM Orders o LEFT JOIN OrderStatusLog l ON o.OrderID = l.OrderID
    GROUP BY o.OrderID
)
SELECT s.StageLevel, s.StageName, COUNT(*) AS OrdersReachedStage
FROM (VALUES (0,'Order Created'),(1,'Workflow Entered'),
             (2,'Bank Login Attempted'),(3,'Bank Connected'),
             (4,'Verification Completed'),(5,'Order Completed')) s(StageLevel,StageName)
CROSS JOIN OrderProgress p
WHERE p.MaxStatusLevel >= s.StageLevel
GROUP BY s.StageLevel, s.StageName
ORDER BY s.StageLevel;
