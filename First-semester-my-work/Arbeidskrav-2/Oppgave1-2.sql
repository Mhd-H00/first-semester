
USE ga_bibliotek;

-- Create Bok table
CREATE TABLE bok (
    ISBN VARCHAR(13) PRIMARY KEY,
    Tittel VARCHAR(255),
    Forfatter VARCHAR(100),
    Forlag VARCHAR(100),
    UtgittÅr INT,
    AntallSider INT
);

-- Create Eksemplar table
CREATE TABLE eksemplar (
    ISBN VARCHAR(13),
    EkNr INT,
    PRIMARY KEY (ISBN, EkNr)
);

-- Create Låner table
CREATE TABLE låner (
    LånerNr INT PRIMARY KEY AUTO_INCREMENT,
    Fornavn VARCHAR(50),
    Etternavn VARCHAR(50),
    Adresse VARCHAR(255)
);

-- Create Utlån table
CREATE TABLE utlån (
    UtlånsNr INT PRIMARY KEY AUTO_INCREMENT,
    LånerNr INT,
    ISBN VARCHAR(13),
    EkNr INT,
    Utlånsdato DATE,
    Levert TINYINT
);

-- Insert data into bok
INSERT INTO bok (ISBN, Tittel, Forfatter, Forlag, UtgittÅr, AntallSider) VALUES
('8203183484', 'Kristin Lavransdatter: kransen', 'Undset, Sigrid', 'Aschehoug', 1920, 323),
('8203192024', 'Fyrtårnet og sirkel for Dalgliesh', 'James, P. D.', 'Aschehoug', 2005, 413),
('8203192032', 'Lasso rundt fru Luna', 'Mykle, Agnar', 'Gyldendal', 1954, 352),
('8203192040', 'Victoria', 'Hamsun, Knut', 'Gyldendal', 1895, 111),
('8203192059', 'Brønnen', 'Bjørneboe, Jens', 'Gyldendal', 1957, 152),
('8203192067', 'Den gamle mannen og havet', 'Hemingway, Ernest', 'Gyldendal', 1952, 99)
('0000000001', 'Et dukkehjem', 'Ibsen, Henrik', 'Gyldendalske Boghandels', 1879, 379);

-- Insert data into eksemplar
INSERT INTO eksemplar (ISBN, EkNr) VALUES
('8203183484', 1),
('8203183484', 2),
('8203192024', 1),
('8203192032', 1),
('8203192040', 1),
('8203192059', 1),
('8203192067', 1);

-- Insert data into låner
INSERT INTO låner (LånerNr, Fornavn, Etternavn, Adresse) VALUES
(1, 'Lise', 'Jensen', 'Erling Skjalgssons gate 56'),
(2, 'Per', 'Olsen', 'Storgata 12'),
(3, 'Kari', 'Hansen', 'Kirkeveien 19'),
(4, 'Anne', 'Larsen', 'Bygdøy allé 9'),
(5, 'Ola', 'Nilsen', 'Oscars gate 32'),
(6, 'Knut', 'Berg', 'Hegdehaugsveien 52'),
(7, 'Arne', 'Aas', 'Henrik Wergelands Allé 47')
(8, 'Mohammad', 'Hoori', 'Flyktning veien 45');

-- Insert data into utlån
INSERT INTO utlån (UtlånsNr, LånerNr, ISBN, EkNr, Utlånsdato, Levert) VALUES
(1, 1, '8203183484', 1, '2022-08-06', 1),
(2, 2, '8203183484', 2, '2022-08-06', 0),
(3, 3, '8203192024', 1, '2022-08-06', 0),
(4, 4, '8203192032', 1, '2022-08-06', 0),
(5, 5, '8203192040', 1, '2022-08-06', 0),
(6, 6, '8203192059', 1, '2022-09-09', 0),
(7, 7, '8203192067', 1, '2022-11-08', 0);
