USE ga_bibliotek;

-- Opprett tabellen 'bok_utvidet'
CREATE TABLE IF NOT EXISTS `bok_utvidet` (
  `ISBN`            VARCHAR(13)     NULL,
  `Tittel`          VARCHAR(255)    NULL,
  `Forfatter`       VARCHAR(100)    NULL,
  `ForfatterFødselsår` SMALLINT     NULL,  -- YEAR(4) er også mulig, men SMALLINT gir fleksibilitet
  `Forlag`          VARCHAR(100)    NULL,
  `ForlagAdresse`   VARCHAR(255)    NULL,
  `UtgittÅr`        YEAR            NULL,
  `AntallSider`     INT             NULL,
  -- Indekser for raskere søk etter ISBN, Forfatter og Forlag
  INDEX `idx_isbn` (`ISBN`),
  INDEX `idx_forfatter` (`Forfatter`),
  INDEX `idx_forlag` (`Forlag`)
) ENGINE=InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_unicode_ci;





  INSERT INTO `bok_utvidet` (
  `ISBN`,
  `Tittel`,
  `Forfatter`,
  `ForfatterFødselsår`,
  `Forlag`,
  `ForlagAdresse`,
  `UtgittÅr`,
  `AntallSider`
) VALUES
  ('8203188443', 'Kristin Lavransdatter: kransen', 'Undset, Sigrid', 1882, 'Aschehoug', 'Drammensveien 99, 0271 Oslo', 1920, 323),
  ('8203203994', 'Fyrtårnet: en ny sak for Dalgliesh', 'James, P. D.', 1920, 'Aschehoug', 'Drammensveien 99, 0271 Oslo', 2005, 413),
  ('8205312443', 'Lasso rundt fru Luna', 'Mykle, Agnar', 1915, 'Gyldendal', 'Drammensveien 30, 0271 Oslo', 1954, 614),
  (NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL);


""""""""""""""""""""""""""""""""""""""""""""



UPDATE bok_utvidet
SET ForlagAdresse = NULL
WHERE ISBN = '8203188443';


""""""""""""""""""""""""""""""""""""""""""""



DROP TABLE bok_utvidet;


""""""""""""""""""""""""""""""""""""""""""""




-- Creating

USE `ga_bibliotek`;

-- Ensure consistent behavior for foreign keys during creation
SET @OLD_FOREIGN_KEY_CHECKS = @@FOREIGN_KEY_CHECKS;
SET FOREIGN_KEY_CHECKS = 0;

-- 1) ForlagForfatter
CREATE TABLE IF NOT EXISTS `Forlag` (
  `ForlagID` INT NOT NULL AUTO_INCREMENT,
  `ForlagNavn` VARCHAR(200) NOT NULL,
  `ForlagAdresse` VARCHAR(255) NULL,
  PRIMARY KEY (`ForlagID`),
  UNIQUE KEY `uq_forlag_navn` (`ForlagNavn`)
) ENGINE=InnoDB;

-- 2) Forfatter
CREATE TABLE IF NOT EXISTS `Forfatter` (
  `ForfatterID` INT NOT NULL AUTO_INCREMENT,
  `ForfatterNavn` VARCHAR(200) NOT NULL,
  `Fødselsår` INT NULL,
  PRIMARY KEY (`ForfatterID`),
  UNIQUE KEY `uq_forfatter_navn_fodselsaar` (`ForfatterNavn`, `Fødselsår`)
) ENGINE=InnoDB;

-- 3) ny_bok
-- NOTE: UtgittÅr is SMALLINT to support historical years (e.g., 1879)
CREATE TABLE IF NOT EXISTS `ny_bok` (
  `ISBN` CHAR(13) NOT NULL,
  `Tittel` VARCHAR(300) NOT NULL,
  `UtgittÅr` SMALLINT NULL,
  `AntallSider` INT NULL,
  `ForlagID` INT NULL,
  PRIMARY KEY (`ISBN`),
  KEY `idx_nybok_forlag` (`ForlagID`),
  CONSTRAINT `fk_nybok_forlag`
    FOREIGN KEY (`ForlagID`)
    REFERENCES `Forlag`(`ForlagID`)
    ON UPDATE CASCADE
    ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 4) bok_forfatter
CREATE TABLE IF NOT EXISTS `bok_forfatter` (
  `ISBN` CHAR(13) NOT NULL,
  `ForfatterID` INT NOT NULL,
  `ForfatterRekkefølge` INT NOT NULL,
  PRIMARY KEY (`ISBN`, `ForfatterID`),
  KEY `idx_bf_isbn` (`ISBN`),
  KEY `idx_bf_forfatter` (`ForfatterID`),
  CONSTRAINT `fk_bf_isbn`
    FOREIGN KEY (`ISBN`)
    REFERENCES `ny_bok`(`ISBN`)
    ON UPDATE CASCADE
    ON DELETE CASCADE,
  CONSTRAINT `fk_bf_forfatter`
    FOREIGN KEY (`ForfatterID`)
    REFERENCES `Forfatter`(`ForfatterID`)
    ON UPDATE CASCADE
    ON DELETE CASCADE
) ENGINE=InnoDB;

-- 5) ny_ksempler
CREATE TABLE IF NOT EXISTS `ny_ksempler` (
  `ISBN` CHAR(13) NOT NULL,
  `EksemplarNr` INT NOT NULL,
  PRIMARY KEY (`ISBN`, `EksemplarNr`),
  KEY `idx_nyksempler_isbn` (`ISBN`),
  CONSTRAINT `fk_nyksempler_isbn`
    FOREIGN KEY (`ISBN`)
    REFERENCES `ny_bok`(`ISBN`)
    ON UPDATE CASCADE
    ON DELETE CASCADE
) ENGINE=InnoDB;

-- Restore foreign key checks
SET FOREIGN_KEY_CHECKS = @OLD_FOREIGN_KEY_CHECKS;


""""""""""""""""""""""""""""""""""""""""""""



USE ga_bibliotek;

START TRANSACTION;

-- 0) Remove all-NULL row in bok_utvidet
DELETE FROM bok_utvidet
WHERE ISBN IS NULL AND Tittel IS NULL AND Forfatter IS NULL
  AND ForfatterFødselsår IS NULL AND Forlag IS NULL
  AND ForlagAdresse IS NULL AND `UtgittÅr` IS NULL
  AND AntallSider IS NULL;

-- 1) FORLAG
INSERT INTO Forlag (ForlagNavn, ForlagAdresse)
SELECT DISTINCT TRIM(bu.Forlag), TRIM(bu.ForlagAdresse)
FROM bok_utvidet bu
WHERE bu.Forlag IS NOT NULL AND TRIM(bu.Forlag) <> ''
ON DUPLICATE KEY UPDATE
  ForlagAdresse = COALESCE(VALUES(ForlagAdresse), Forlag.ForlagAdresse);

INSERT INTO Forlag (ForlagNavn, ForlagAdresse)
SELECT DISTINCT TRIM(b.Forlag), NULL
FROM bok b
LEFT JOIN Forlag f ON f.ForlagNavn = TRIM(b.Forlag)
WHERE b.Forlag IS NOT NULL AND TRIM(b.Forlag) <> ''
  AND f.ForlagID IS NULL;

-- 2) FORFATTER
INSERT INTO Forfatter (ForfatterNavn, `Fødselsår`)
SELECT DISTINCT TRIM(bu.Forfatter), bu.ForfatterFødselsår
FROM bok_utvidet bu
WHERE bu.Forfatter IS NOT NULL AND TRIM(bu.Forfatter) <> ''
ON DUPLICATE KEY UPDATE ForfatterNavn = VALUES(ForfatterNavn);

INSERT INTO Forfatter (ForfatterNavn, `Fødselsår`)
SELECT DISTINCT TRIM(b.Forfatter), NULL
FROM bok b
LEFT JOIN Forfatter f ON f.ForfatterNavn = TRIM(b.Forfatter)
WHERE b.Forfatter IS NOT NULL AND TRIM(b.Forfatter) <> ''
  AND f.ForfatterID IS NULL;

-- 3) ny_bok
INSERT INTO ny_bok (ISBN, Tittel, `UtgittÅr`, AntallSider, ForlagID)
SELECT TRIM(bu.ISBN), bu.Tittel, bu.`UtgittÅr`, bu.AntallSider, f.ForlagID
FROM bok_utvidet bu
JOIN Forlag f ON f.ForlagNavn = TRIM(bu.Forlag)
WHERE bu.ISBN IS NOT NULL AND TRIM(bu.ISBN) <> ''
  AND bu.Tittel IS NOT NULL AND TRIM(bu.Tittel) <> ''
ON DUPLICATE KEY UPDATE
  Tittel = VALUES(Tittel),
  `UtgittÅr` = VALUES(`UtgittÅr`),
  AntallSider = VALUES(AntallSider),
  ForlagID = VALUES(ForlagID);

INSERT INTO ny_bok (ISBN, Tittel, `UtgittÅr`, AntallSider, ForlagID)
SELECT TRIM(b.ISBN), b.Tittel, b.`UtgittÅr`, b.AntallSider, f.ForlagID
FROM bok b
JOIN Forlag f ON f.ForlagNavn = TRIM(b.Forlag)
LEFT JOIN ny_bok nb ON nb.ISBN = TRIM(b.ISBN)
WHERE b.ISBN IS NOT NULL AND TRIM(b.ISBN) <> ''
  AND nb.ISBN IS NULL;

-- 4) bok_forfatter
INSERT INTO bok_forfatter (ISBN, ForfatterID, ForfatterRekkefølge)
SELECT DISTINCT TRIM(bu.ISBN), ft.ForfatterID, 1
FROM bok_utvidet bu
JOIN Forfatter ft ON ft.ForfatterNavn = TRIM(bu.Forfatter)
 AND (ft.`Fødselsår` <=> bu.ForfatterFødselsår)
JOIN ny_bok nb ON nb.ISBN = TRIM(bu.ISBN)
WHERE bu.ISBN IS NOT NULL AND TRIM(bu.ISBN) <> ''
ON DUPLICATE KEY UPDATE ForfatterRekkefølge = VALUES(ForfatterRekkefølge);

INSERT INTO bok_forfatter (ISBN, ForfatterID, ForfatterRekkefølge)
SELECT DISTINCT TRIM(b.ISBN), ft.ForfatterID, 1
FROM bok b
JOIN Forfatter ft ON ft.ForfatterNavn = TRIM(b.Forfatter)
JOIN ny_bok nb ON nb.ISBN = TRIM(b.ISBN)
LEFT JOIN bok_forfatter bf ON bf.ISBN = TRIM(b.ISBN) AND bf.ForfatterID = ft.ForfatterID
WHERE b.ISBN IS NOT NULL AND TRIM(b.ISBN) <> '' AND bf.ISBN IS NULL;

-- 5) ny_ksempler
INSERT IGNORE INTO ny_ksempler (ISBN, EksemplarNr)
SELECT TRIM(e.ISBN), e.EkNr FROM eksemplar e;

COMMIT;



""""""""""""""""""""""""""""""""""""""""""""



SELECT COUNT(*) AS antall_forlag FROM Forlag;
SELECT COUNT(*) AS antall_forfattere FROM Forfatter;
SELECT COUNT(*) AS antall_boker FROM ny_bok;
SELECT COUNT(*) AS antall_bok_forfatter FROM bok_forfatter;
SELECT COUNT(*) AS antall_eksemplar FROM ny_ksempler;