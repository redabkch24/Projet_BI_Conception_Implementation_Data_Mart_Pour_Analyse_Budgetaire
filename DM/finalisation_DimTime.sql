USE BEntreprise_DM;
GO

ALTER TABLE DimTime ADD date_PK INT;
GO


UPDATE DimTime 
SET date_PK = CAST(CONVERT(CHAR(8), PKDate, 112) AS INT);
GO

-- Maintenant il faut enlever primary key de pk_date (je le fais manuellement) + j'ai change le nom de colonne de pk_dateen Date_Number
-- date_PK devient primary key