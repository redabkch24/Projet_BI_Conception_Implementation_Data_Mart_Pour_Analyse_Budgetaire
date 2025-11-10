USE BEntreprise_DM
GO 


CREATE TABLE DimDepartment(

	department_ID INT IDENTITY(1,1) PRIMARY KEY,
	DeparmentName VARCHAR(20)

)
GO

CREATE TABLE DimCategory(

	category_ID INT IDENTITY(1,1) PRIMARY KEY,
	CategoryName VARCHAR(20),
	DepenseType VARCHAR(20)

)
GO

CREATE TABLE FactBudget(

	date_FK INT,
	department_FK INT,
	category_FK INT,
	plannedAmount DECIMAL(18,4),
	actualAmount DECIMAL(18,4)

)
GO