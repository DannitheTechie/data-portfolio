-- Antique shop: data model, sales transactions and a referential integrity check.
-- A small rewrite of a coursework exercise with its own schema and fictional rows.
-- Run top to bottom in MySQL 8 or MariaDB.

DROP DATABASE IF EXISTS antique_shop;
CREATE DATABASE antique_shop;
USE antique_shop;

CREATE TABLE VENDOR (
  VendorID   INT AUTO_INCREMENT PRIMARY KEY,
  VendorName VARCHAR(60) NOT NULL
);

CREATE TABLE ITEM (
  ItemID          INT AUTO_INCREMENT PRIMARY KEY,
  ItemDescription VARCHAR(100) NOT NULL,
  PurchaseDate    DATE NOT NULL,
  ItemCost        DECIMAL(9,2) NOT NULL,
  ItemPrice       DECIMAL(9,2) NOT NULL,
  VendorID        INT NOT NULL,
  FOREIGN KEY (VendorID) REFERENCES VENDOR (VendorID)
);

-- ReferredBy and Supervisor are recursive relationships: a table that references itself
CREATE TABLE CUSTOMER (
  CustomerID INT AUTO_INCREMENT PRIMARY KEY,
  FullName   VARCHAR(60) NOT NULL,
  ReferredBy INT NULL,
  FOREIGN KEY (ReferredBy) REFERENCES CUSTOMER (CustomerID)
);

CREATE TABLE EMPLOYEE (
  EmployeeID INT AUTO_INCREMENT PRIMARY KEY,
  FullName   VARCHAR(60) NOT NULL,
  Supervisor INT NULL,
  FOREIGN KEY (Supervisor) REFERENCES EMPLOYEE (EmployeeID)
);

CREATE TABLE SALE (
  SaleID     INT AUTO_INCREMENT PRIMARY KEY,
  CustomerID INT NOT NULL,
  EmployeeID INT NOT NULL,
  SaleDate   DATE NOT NULL,
  SubTotal   DECIMAL(9,2) NOT NULL,
  Tax        DECIMAL(9,2) NOT NULL,
  Total      DECIMAL(9,2) NOT NULL,
  FOREIGN KEY (CustomerID) REFERENCES CUSTOMER (CustomerID),
  FOREIGN KEY (EmployeeID) REFERENCES EMPLOYEE (EmployeeID)
);

CREATE TABLE SALE_ITEM (
  SaleID        INT NOT NULL,
  SaleItemID    INT NOT NULL,
  ItemID        INT NOT NULL,
  Quantity      INT NOT NULL,
  ItemPrice     DECIMAL(9,2) NOT NULL,
  ExtendedPrice DECIMAL(9,2) NOT NULL,
  PRIMARY KEY (SaleID, SaleItemID),
  FOREIGN KEY (SaleID) REFERENCES SALE (SaleID),   -- no ON DELETE CASCADE
  FOREIGN KEY (ItemID) REFERENCES ITEM (ItemID)
);

INSERT INTO VENDOR (VendorName) VALUES ('Harbor Finds');
INSERT INTO CUSTOMER (FullName, ReferredBy) VALUES ('Riley Park', NULL), ('Sam Ortiz', 1);
INSERT INTO EMPLOYEE (FullName, Supervisor) VALUES ('Jordan Lee', NULL), ('Casey Kim', 1);
INSERT INTO ITEM (ItemDescription, PurchaseDate, ItemCost, ItemPrice, VendorID)
VALUES ('Desk Lamp', '2021-01-10', 30.00, 55.00, 1);

-- 1. Update a description
UPDATE ITEM SET ItemDescription = 'Desk Lamps' WHERE ItemDescription = 'Desk Lamp';

-- 2. Add a new item, then sell it, keeping the three inserts in one transaction
START TRANSACTION;

INSERT INTO ITEM (ItemDescription, PurchaseDate, ItemCost, ItemPrice, VendorID)
VALUES ('Candles', '2021-02-15', 36.00, 60.00, 1);
SET @item_id = LAST_INSERT_ID();

INSERT INTO SALE (CustomerID, EmployeeID, SaleDate, SubTotal, Tax, Total)
VALUES (2, 2, '2021-02-17', 60.00, 4.98, 64.98);
SET @sale_id = LAST_INSERT_ID();

INSERT INTO SALE_ITEM (SaleID, SaleItemID, ItemID, Quantity, ItemPrice, ExtendedPrice)
VALUES (@sale_id, 1, @item_id, 1, 60.00, 60.00);

COMMIT;

SELECT s.SaleID, c.FullName AS Customer, e.FullName AS SoldBy, i.ItemDescription, s.Total
FROM SALE s
JOIN CUSTOMER c ON c.CustomerID = s.CustomerID
JOIN EMPLOYEE e ON e.EmployeeID = s.EmployeeID
JOIN SALE_ITEM si ON si.SaleID = s.SaleID
JOIN ITEM i ON i.ItemID = si.ItemID;

-- Self-joins across the recursive relationships
SELECT c.FullName AS Customer, r.FullName AS ReferredBy
FROM CUSTOMER c LEFT JOIN CUSTOMER r ON r.CustomerID = c.ReferredBy;

SELECT e.FullName AS Employee, s.FullName AS Supervisor
FROM EMPLOYEE e LEFT JOIN EMPLOYEE s ON s.EmployeeID = e.Supervisor;

-- 3. Delete the sale.
-- "DELETE FROM SALE WHERE SaleID = @sale_id;" fails at this point, because SALE_ITEM
-- still references the sale and the foreign key does not cascade. Delete the line items first.
START TRANSACTION;
DELETE FROM SALE_ITEM WHERE SaleID = @sale_id;
DELETE FROM SALE WHERE SaleID = @sale_id;
COMMIT;

SELECT COUNT(*) AS RemainingSales FROM SALE;
