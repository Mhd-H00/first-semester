#3-1#
SELECT
    f.UtgittÅr
from ga_bibliotek.bok f
where UtgittÅr > 2000;



#3-2#
select
    f.Tittel,
    f.Forfatter
from ga_bibliotek.bok f
order by Forfatter;

# Ordering direction is redundant here#



#3-3#
Select
    f.AntalSider,
    f.Tittel
from ga_bibliotek.bok f
where AntalSider > 300;

#3-4#
#INSERT INTO bok (ISBN, Tittel, Forfatter, Forlag, UtgittÅr, AntalSider) VALUES
('0000000001', 'Et dukkehjem', 'Ibsen, Henrik', 'Gyldendalske Boghandels', 1879, 379);#
# i used # here to make sure that the book is not inserted everytime i run assignment 3 sql file.

#3-5#
#insert into låner (LånerNr, Fornavn, Etternavn, Adresse) values
(LånerNr '8', Fornavn 'Mohammad', Etternavn'Hoori', Adresse'Flyktning veien 45');#
My privious code did nor work. Not entirely sure why.
I used the following code to insert a new borrower.
#INSERT INTO låner (LånerNr, Fornavn, Etternavn, Adresse) VALUES
(8, 'Mohammad', 'Hoori', 'Flyktning veien 45');#
# i used # here to make sure that the book is not inserted everytime i run assignment 3 sql file.
#i copied the second code from ga_bibliotek.sql file#


#3-6#
UPDATE låner
SET Adresse = CONCAT('Flyktning veien ', FLOOR(1 + RAND() * 100))
WHERE LånerNr = 8;
"""#I asked AI about what is function can i use tp update the address randomly many times. I did this to not use #
to be easier for you to run the code. Dynamice update example help to generate 100 address.#
"""

#3-7#
SELECT Fornavn, Etternavn, Tittel
FROM utlån
JOIN låner ON utlån.LånerNr = låner.LånerNr
JOIN bok ON utlån.ISBN = bok.ISBN
WHERE Levert = 0;


#3-8#

SELECT
    b.Tittel,
    COUNT(e.EkNr) AS AntallEksemplarer
FROM bok AS b
LEFT JOIN eksemplar AS e ON b.ISBN = e.ISBN
GROUP BY b.Tittel;
#left join is used to get books with zero copies#


#3-9#

SELECT
    b.ISBN,
    b.Tittel,
    COUNT(e.EkNr) AS AntallEksemplarer
FROM bok AS b
LEFT JOIN eksemplar AS e ON b.ISBN = e.ISBN
GROUP BY b.ISBN, b.Tittel
ORDER BY AntallEksemplarer;


#3-10#

select
    b.Tittel,
    count(u.UtlånsNr) as Antallutlånperbok
from bok as b
join utlån as u on b.ISBN = u.ISBN
group by b.Tittel
order by Antallutlånperbok;



#3-11#


SELECT
    b.Tittel
FROM bok AS b
LEFT JOIN utlån AS u ON b.ISBN = u.ISBN
WHERE u.UtlånsNr IS NULL;

#3-12#


SELECT
    b.Forfatter,
    COUNT(u.UtlånsNr) AS AntallUtlånteBøkerPerForfatter
FROM bok AS b
JOIN utlån AS u ON b.ISBN = u.ISBN
GROUP BY b.Forfatter
ORDER BY AntallUtlånteBøkerPerForfatter;