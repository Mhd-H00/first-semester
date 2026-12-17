import mysql.connector
from mysql.connector import Error

#Oppgave4-A

def connect_to_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            username="root",
            password="YOUR_DB_PASSWORD",
            database="ga_bibliotek"
        )

        if connection.is_connected():
            print("Connected to ga_bibliotek")
            return connection
    except Error:
        print(f"Failed to connect to database.")
        return None



#Oppgave4-B

def select_all_books():
    connection = connect_to_database()
    if connection:
        try:
            cursor = connection.cursor()
            query = "select ISBN, Tittel, Forfatter, Forlag, UtgittÅr, AntalSider From ga_bibliotek.bok;"
            cursor.execute(query)
            results = cursor.fetchall()

            print("All Books:")
            for row in results:
                print(row)
        except Error as e:
            print(f"Failed to select all books:{e}")
        finally:
            connection.close()

select_all_books()

#Oppgave4-C

def search_book():
    searchword = input("Search Here (Title or Author): ").strip()

    connection = connect_to_database()
    if connection:
        try:
            cursor = connection.cursor()


            query = """
                    SELECT ISBN, Tittel, Forfatter, Forlag, UtgittÅr, AntalSider
                    FROM ga_bibliotek.bok
                    WHERE LOWER(Tittel) LIKE %s \
                       OR LOWER(Forfatter) LIKE %s; \
                    """
            searchword_param = f"%{searchword.lower()}%"
            cursor.execute(query, (searchword_param, searchword_param))
            resultater = cursor.fetchall()


            if resultater:
                print(f"\nBooks Matched '{searchword}':")
                for bok in resultater:
                    print(f"Title: {bok[1]}, Author: {bok[2]}")
            else:
                print("Nothing found.")

        except Error as e:
            print(f"Error while searching: {e}")
        finally:
            connection.close()
    else:
        print("Cannot connect to ga_bibliotek.")


search_book()



