For å kunne jobbe med bokutlån filen. Har jeg lastet opp filen til samme sql database som vi har jobbet med før. Container ID: 5339a2a7c1601ecb1cd19a70ee3573ee7ced104dbf8895a6983bb792417029e5.
Vi laste opp filen på følgende måte:
    1. Create a new schema in the connected server and give the schema a name. for me i chose to give the schema bokutlaan name to avoid using norwegian characters.
    2. Right click on the new created schema in MySQL workbench and Table Data Import Wizard. Important to use utf8mb4 for handling norwegian letters.




DROP DATABASE IF EXISTS ga_bibliotek;
CREATE DATABASE IF NOT EXISTS ga_bibliotek;
ALTER DATABASE ga_bibliotek CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;





CHANGE LÃ¥neperiode Låneperiode TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci DEFAULT NULL;


UPDATE bokutlån
SET Boktittel = REPLACE(Boktittel, 'Ã¦', 'æ')
WHERE Boktittel LIKE '%Ã¦%';

UPDATE bokutlån
SET Boktittel = REPLACE(Boktittel, 'Ã¸', 'ø')
WHERE Boktittel LIKE '%Ã¸%';

UPDATE bokutlån
SET Boktittel = REPLACE(Boktittel, 'Ã¥', 'å')
WHERE Boktittel LIKE '%Ã¥%';
Hvis man får Error Code 1175 i MySQL Workbench kan mann endre trygghet på databasen midlertidig: ** HUSK Å ENDRE FRA SET SQL_SAFE_UPDATES = 0; TIL SET SQL_SAFE_UPDATES = 1; ETTER DU OPPDATERE BOKSTAVE


SET SQL_SAFE_UPDATES = 0;

UPDATE bokutlån
SET Boktittel = REPLACE(Boktittel, 'Ã¦', 'æ')
WHERE Boktittel LIKE '%Ã¦%';




Hvis man får Error Code 1175 i MySQL Workbench kan mann endre trygghet på databasen midlertidig: ** HUSK Å ENDRE FRA SET SQL_SAFE_UPDATES = 0; TIL SET SQL_SAFE_UPDATES = 1; ETTER DU OPPDATERE BOKSTAVE


SET SQL_SAFE_UPDATES = 0;

UPDATE bokutlån
SET Boktittel = REPLACE(Boktittel, 'Ã¦', 'æ')
WHERE Boktittel LIKE '%Ã¦%';




# sjekke duplitter i rad

select
    case
        when exists(
            select 1 from
            låner
            group by LånerID
            having count(*) > 1
        )
    then'I found some duplicates'
    else'I did not find ant duplicates'
end duplicate_check;











SELECT city.Name AS City, country.Name AS Country
FROM city
INNER JOIN country ON city.CountryCode = country.Code
ORDER BY Country;



USE ga_bibliotek;

UPDATE bok SET Tittel