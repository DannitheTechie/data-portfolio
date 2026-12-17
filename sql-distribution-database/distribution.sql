-- Wholesale distribution database (MySQL)
-- Five related tables, analytical queries and data maintenance.
-- All sample rows are fictional.

DROP DATABASE IF EXISTS distribution;
CREATE DATABASE distribution;
USE distribution;

-- 1. Schema ------------------------------------------------------------
CREATE TABLE Reps (
    Rep_Num     DECIMAL(2,0) NOT NULL,
    Last_Name   VARCHAR(15),
    First_Name  VARCHAR(15),
    Comm_Rate   DECIMAL(3,2),
    PRIMARY KEY (Rep_Num)
);

CREATE TABLE Customers (
    Customer_Num   DECIMAL(3,0) NOT NULL,
    Customer_Name  VARCHAR(30),
    City           VARCHAR(20),
    Balance        DECIMAL(8,2),
    Credit_Limit   DECIMAL(8,2),
    Rep_Num        DECIMAL(2,0),
    PRIMARY KEY (Customer_Num),
    FOREIGN KEY (Rep_Num) REFERENCES Reps(Rep_Num)
);

CREATE TABLE Orders (
    Order_Num     DECIMAL(5,0) NOT NULL,
    Order_Date    DATE,
    Customer_Num  DECIMAL(3,0),
    PRIMARY KEY (Order_Num),
    FOREIGN KEY (Customer_Num) REFERENCES Customers(Customer_Num)
);

CREATE TABLE Items (
    Item_Num      CHAR(4) NOT NULL,
    Description   VARCHAR(30),
    Qty_On_Hand   DECIMAL(4,0),
    Category      CHAR(3),
    Storehouse    CHAR(1),
    Retail_Price  DECIMAL(6,2),
    PRIMARY KEY (Item_Num)
);

CREATE TABLE Order_Lines (
    Order_Num     DECIMAL(5,0) NOT NULL,
    Item_Num      CHAR(4) NOT NULL,
    Num_Ordered   DECIMAL(3,0),
    Quoted_Price  DECIMAL(6,2),
    PRIMARY KEY (Order_Num, Item_Num),
    FOREIGN KEY (Order_Num) REFERENCES Orders(Order_Num),
    FOREIGN KEY (Item_Num)  REFERENCES Items(Item_Num)
);

-- 2. Sample data -------------------------------------------------------
INSERT INTO Reps VALUES
 (10,'Rivera','Ana',0.06), (20,'Brooks','Marcus',0.08), (30,'Chen','Lily',0.06);

INSERT INTO Customers VALUES
 (101,'Maple Street Toys','Decatur', 1250.00, 7500,10),
 (102,'Peachtree Gifts','Atlanta',    480.00,10000,20),
 (103,'Harbor Hobby Shop','Savannah',3900.00, 7500,30),
 (104,'Corner Game Cafe','Macon',     920.00, 5000,10),
 (105,'Museum Store','Athens',       2100.00,10000,20),
 (106,'Family Fun Outlet','Augusta', 5300.00, 5000,30);

INSERT INTO Items VALUES
 ('GM01','Strategy Board Game', 80,'GME','1',34.99),
 ('GM02','Card Game Set',      120,'GME','2',12.50),
 ('GM03','Travel Chess',        35,'GME','3',24.00),
 ('GM04','Domino Set',          60,'GME','2',18.75),
 ('TY01','Wooden Train',        15,'TOY','1',89.95),
 ('TY02','Block Set',           40,'TOY','3',45.00),
 ('PZ01','Brain Teaser',        55,'PZL','1',14.95);

INSERT INTO Orders VALUES
 (50001,'2026-03-02',101), (50002,'2026-03-02',102), (50003,'2026-03-05',103),
 (50004,'2026-03-05',104), (50005,'2026-03-05',105), (50006,'2026-03-09',101);

INSERT INTO Order_Lines VALUES
 (50001,'GM01',10,32.99), (50001,'PZ01',12,13.50),
 (50002,'TY01', 2,85.00),
 (50003,'GM02',30,11.00), (50003,'TY02', 5,42.00),
 (50004,'GM03', 8,22.00),
 (50005,'GM04',15,17.00), (50005,'TY01', 3,86.00),
 (50006,'GM01', 4,33.50);

-- 3. Analysis ----------------------------------------------------------
-- Q1. Which games hold more than $1,500 of inventory?
SELECT Item_Num, Description, Qty_On_Hand * Retail_Price AS Inventory_Value
FROM   Items
WHERE  Category = 'GME' AND Qty_On_Hand * Retail_Price > 1500
ORDER  BY Inventory_Value;

-- Q2. Which customers owe more than the average balance? (subquery)
SELECT Customer_Num, Customer_Name, Balance
FROM   Customers
WHERE  Balance > (SELECT AVG(Balance) FROM Customers);

-- Q3. How many customers have each credit limit? (GROUP BY)
SELECT Credit_Limit, COUNT(*) AS Number_Of_Customers
FROM   Customers
GROUP  BY Credit_Limit;

-- Q4. What was each order on 2026-03-05 worth? (multi-table JOIN)
SELECT o.Order_Num, c.Customer_Name, SUM(l.Num_Ordered * l.Quoted_Price) AS Order_Total
FROM   Orders o
JOIN   Customers c   ON c.Customer_Num = o.Customer_Num
JOIN   Order_Lines l ON l.Order_Num    = o.Order_Num
WHERE  o.Order_Date = '2026-03-05'
GROUP  BY o.Order_Num, c.Customer_Name;

-- Q5. How much commission has each rep earned?
SELECT CONCAT(r.First_Name,' ',r.Last_Name) AS Rep_Name,
       ROUND(r.Comm_Rate * SUM(l.Num_Ordered * l.Quoted_Price), 2) AS Total_Commission
FROM   Reps r
JOIN   Customers c   ON c.Rep_Num      = r.Rep_Num
JOIN   Orders o      ON o.Customer_Num = c.Customer_Num
JOIN   Order_Lines l ON l.Order_Num    = o.Order_Num
GROUP  BY r.Rep_Num, r.First_Name, r.Last_Name, r.Comm_Rate
ORDER  BY Total_Commission DESC;

-- 4. Data maintenance --------------------------------------------------
CREATE TABLE Games AS SELECT * FROM Items WHERE Category = 'GME';

-- 10% price cut on overstocked games (safe-update mode off for this step)
SET SQL_SAFE_UPDATES = 0;
UPDATE Games SET Retail_Price = Retail_Price * 0.90 WHERE Qty_On_Hand > 50;

-- Remove items held in storehouse 2
DELETE FROM Games WHERE Storehouse = '2';
SET SQL_SAFE_UPDATES = 1;

SELECT * FROM Games;
DROP TABLE Games;
