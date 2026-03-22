CREATE DATABASE banking_system;
USE banking_system;

CREATE TABLE Customers(
CustomerID INT PRIMARY KEY,
Name VARCHAR(50) NOT NULL,
Email VARCHAR(50) UNIQUE,
Phone_no varchar(15) UNIQUE,
Address VARCHAR(100),
CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP);

CREATE TABLE Branches (
    BranchID INT PRIMARY KEY,
    BranchName VARCHAR(50),
    BranchAddress VARCHAR(100)
);

CREATE TABLE Accounts (
    AccountID INT PRIMARY KEY AUTO_INCREMENT,
    CustomerID INT,
    AccountType ENUM('Savings','Current'),
    Balance DECIMAL(12,2) DEFAULT 0.00 CHECK(Balance>=0),
    Status ENUM('Active','Closed') DEFAULT 'Active',
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID));
ALTER TABLE Accounts
ADD COLUMN BranchID INT,
ADD CONSTRAINT fk_branch
FOREIGN KEY (BranchID) REFERENCES Branches(BranchID);


CREATE TABLE Transactions (
    TransactionID INT PRIMARY KEY AUTO_INCREMENT,
    TransactionDate TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    AccountID INT,
    TransactionType VARCHAR(20),
    Amount DECIMAL(10,2),
    FOREIGN KEY (AccountID) REFERENCES Accounts(AccountID)
);

-- Customers table (15 entries)
INSERT INTO Customers(CustomerID, Name, Address, Phone_no, Email) VALUES
(101, 'Tanisha Garg', 'Delhi', '9876543210', 'tanisha@gmail.com'),
(102, 'Rohit Sharma', 'Mumbai', '9876500011', 'rohit@gmail.com'),
(103, 'Aarav Mehta', 'Chennai', '9988776655', 'aarav@gmail.com'),
(104, 'Priya Singh', 'Bangalore', '9876541122', 'priya@gmail.com'),
(105, 'Karan Verma', 'Hyderabad', '9876543344', 'karan@gmail.com'),
(106, 'Ananya Patel', 'Ahmedabad', '9876512233', 'ananya@gmail.com'),
(107, 'Raghav Kapoor', 'Pune', '9876523344', 'raghav@gmail.com'),
(108, 'Sanya Iyer', 'Kochi', '9876534455', 'sanya@gmail.com'),
(109, 'Aditya Nair', 'Trivandrum', '9876545566', 'aditya@gmail.com'),
(110, 'Meera Reddy', 'Visakhapatnam', '9876556677', 'meera@gmail.com'),
(111, 'Vikram Choudhary', 'Jaipur', '9876567788', 'vikram@gmail.com'),
(112, 'Isha Jain', 'Lucknow', '9876578899', 'isha@gmail.com'),
(113, 'Devansh Malhotra', 'Kolkata', '9876589900', 'devansh@gmail.com'),
(114, 'Nisha Roy', 'Patna', '9876590011', 'nisha@gmail.com'),
(115, 'Aman Desai', 'Surat', '9876501122', 'aman@gmail.com');


INSERT INTO Branches VALUES
(1,'Delhi','Delhi'),
(2,'Mumbai','Mumbai'),
(3,'Chennai','Chennai'),
(4,'Bangalore','Bangalore'),
(5,'Hyderabad','Hyderabad');

INSERT INTO Accounts (CustomerID, BranchID, AccountType, Balance) VALUES
(101, 1, 'Savings', 50000),
(102, 2, 'Current', 120000),
(103, 3, 'Savings', 80000),
(104, 4, 'Savings', 60000),
(105, 5, 'Current', 150000),
(106, 1, 'Savings', 70000),
(107, 2, 'Current', 90000),
(108, 3, 'Savings', 55000),
(109, 4, 'Savings', 65000),
(110,5, 'Current', 85000),
(111,1, 'Savings', 40000),
(112,2, 'Current', 95000),
(113,3, 'Savings', 110000),
(114,4, 'Savings', 72000),
(115,5, 'Current', 130000);



INSERT INTO Transactions(AccountID, TransactionType, Amount, TransactionDate) VALUES
(1, 'Deposit', 10000, '2025-12-01'),
(1, 'Withdraw', 5000, '2025-12-02'),

(2, 'Deposit', 20000, '2025-12-03'),
(2, 'Withdraw', 10000, '2025-12-07'),
(2, 'Deposit', 10000, '2025-12-24'),

(3, 'Withdraw', 15000, '2025-12-04'),
(3, 'Deposit', 20000, '2025-12-08'),
(3, 'Withdraw', 5000, '2025-12-25'),

(4, 'Deposit', 25000, '2025-12-05'),
(4, 'Withdraw', 7000, '2025-12-26'),

(5, 'Withdraw', 30000, '2025-12-06'),
(5, 'Deposit', 20000, '2025-12-27'),

(6, 'Deposit', 15000, '2025-12-09'),
(6, 'Withdraw', 5000, '2025-12-10'),
(6, 'Withdraw', 3000, '2025-12-28'),

(7, 'Deposit', 20000, '2025-12-11'),
(7, 'Withdraw', 15000, '2025-12-29'),

(8, 'Deposit', 10000, '2025-12-12'),
(8, 'Withdraw', 2000, '2025-12-13'),
(8, 'Deposit', 5000, '2025-12-30'),

(9, 'Deposit', 12000, '2025-12-14'),

(10, 'Withdraw', 15000, '2025-12-15'),

(11, 'Deposit', 8000, '2025-12-16'),

(12, 'Deposit', 25000, '2025-12-17'),
(12, 'Withdraw', 10000, '2025-12-18'),

(13, 'Deposit', 30000, '2025-12-19'),

(14, 'Withdraw', 12000, '2025-12-20'),

(15, 'Deposit', 40000, '2025-12-21'),
(15, 'Withdraw', 15000, '2025-12-22');


select * from Customers;
select * from Accounts;
select * from Transactions;

-- 1. Customer details with account info
SELECT c.Name, a.AccountID, b.BranchName, a.Balance, a.AccountType
FROM Customers c
JOIN Accounts a ON c.CustomerID = a.CustomerID
JOIN Branches b ON a.BranchID = b.BranchID;

-- 2. Total balance per branch
SELECT b.BranchName, SUM(a.Balance) AS Total_Balance
FROM Accounts a
JOIN Branches b ON a.BranchID = b.BranchID
GROUP BY b.BranchName;


-- 3. Customers with high-value transactions (> 10000)
SELECT c.Name, t.TransactionType, t.Amount
FROM Customers c
JOIN Accounts a ON c.CustomerID = a.CustomerID
JOIN Transactions t ON a.AccountID = t.AccountID
WHERE t.Amount > 10000;

-- 4. All transactions of a specific customer (Tanisha Garg)
SELECT c.Name, t.TransactionType, t.Amount
FROM Customers c
JOIN Accounts a ON c.CustomerID = a.CustomerID
JOIN Transactions t ON a.AccountID = t.AccountID
WHERE c.Name = 'Tanisha Garg';

-- 5. Total number of customers per branch
SELECT 
    b.BranchName,
    COUNT(DISTINCT a.CustomerID) AS Total_Customers
FROM Accounts a
JOIN Branches b ON a.BranchID = b.BranchID
GROUP BY b.BranchName;


-- Highest transaction per customer

SELECT c.Name, MAX(t.Amount) AS Max_Transaction
FROM Customers c
JOIN Accounts a ON c.CustomerID = a.CustomerID
JOIN Transactions t ON a.AccountID = t.AccountID
GROUP BY c.Name;

-- Average balance per account type

SELECT AccountType, Round(AVG(Balance),2) AS Avg_Balance
FROM Accounts
GROUP BY AccountType;

-- Number of transactions per branch

SELECT b.BranchName, COUNT(t.TransactionID) AS Total_Transactions
FROM Transactions t
JOIN Accounts a ON t.AccountID = a.AccountID
JOIN Branches b ON a.BranchID = b.BranchID
GROUP BY b.BranchName;


-- Total deposits and withdrawals separately

SELECT t.TransactionType, SUM(t.Amount) AS Total_Amount
FROM Transactions t
GROUP BY t.TransactionType;

SELECT t.TransactionID, c.Name, t.TransactionType, t.Amount
FROM Transactions t
JOIN Accounts a ON t.AccountID = a.AccountID
JOIN Customers c ON a.CustomerID = c.CustomerID;


#CREATE TRIGGERS
DELIMITER $$

CREATE TRIGGER trg_update_balance
AFTER INSERT ON Transactions
FOR EACH ROW
BEGIN
    IF NEW.TransactionType = 'Deposit' THEN
        UPDATE Accounts
        SET Balance = Balance + NEW.Amount
        WHERE AccountID = NEW.AccountID;

    ELSEIF NEW.TransactionType = 'Withdraw' THEN
        UPDATE Accounts
        SET Balance = Balance - NEW.Amount
        WHERE AccountID = NEW.AccountID;
    END IF;
END$$

DELIMITER ;


#DEPOSIT MONEY
DELIMITER $$

CREATE PROCEDURE deposit_money(
    IN acc_id INT,
    IN amt DECIMAL(12,2)
)
BEGIN
    INSERT INTO Transactions(AccountID, TransactionType, Amount)
    VALUES (acc_id,'Deposit',amt);
END$$

DELIMITER ;


#WITHDRAW MONEY
DELIMITER $$

CREATE PROCEDURE withdraw_money(
    IN acc_id INT,
    IN amt DECIMAL(12,2)
)
BEGIN
    DECLARE bal DECIMAL(12,2);

    SELECT Balance INTO bal
    FROM Accounts
    WHERE AccountID = acc_id;

    IF bal >= amt THEN
        INSERT INTO Transactions(AccountID, TransactionType, Amount)
        VALUES (acc_id,'Withdraw',amt);
    ELSE
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Insufficient Balance';
    END IF;
END$$

DELIMITER ;


USE banking_system;

-- Check if procedures exist
SHOW PROCEDURE STATUS WHERE Db = 'banking_system';

-- Check if trigger exists
SHOW TRIGGERS;

-- Test deposit procedure manually
CALL deposit_money(1, 1000);

-- Check if balance updated
SELECT * FROM Accounts WHERE AccountID = 1;

-- Check if transaction recorded
SELECT * FROM Transactions WHERE AccountID = 1 ORDER BY TransactionDate DESC LIMIT 1;


