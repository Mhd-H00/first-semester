import mysql.connector
from mysql.connector import Error


def connect_to_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="YOUR_DB_PASSWORD",
            database="ga_bibliotek"
        )

        if connection.is_connected():
            print("Connected to ga_bibliotek")
            return connection
    except Error:
        print(f"Failed to connect to database.")
        return None


def register_loan(lnr, isbn, eksnr, utlånsdato):
    connection = connect_to_database()
    if not connection:
        return False, "Failed to connect to ga_bibliotek."

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(1) FROM ga_bibliotek.eksemplar WHERE ISBN=%s AND EkNr=%s;", (isbn, eksnr))
        ek_exist = cursor.fetchone()[0]
        if ek_exist == 0:
            return False, f"Copy not found: ISBN={isbn}, EkNr={eksnr}"


        cursor.execute("SELECT COUNT(1) FROM ga_bibliotek.utlån WHERE ISBN=%s AND EkNr=%s AND Levert=0;", (isbn, eksnr))
        already_out = cursor.fetchone()[0]
        if already_out > 0:
            return False, f"Copy is already on loan: ISBN={isbn}, EkNr={eksnr}"


        insert_sql = """
                     INSERT INTO ga_bibliotek.utlån (LånerNr, ISBN, EkNr, Utlånsdato, Levert)
                     VALUES (%s, %s, %s, %s, 0); \
                     """
        cursor.execute(insert_sql, (lnr, isbn, eksnr, utlånsdato))
        connection.commit()
        return True, f"Loan registered for LånerNr={lnr}, ISBN={isbn}, EkNr={eksnr} on {utlånsdato}"
    except Error as e:
        connection.rollback()
        return False, f"Error registering loan: {e}"
    finally:
        connection.close()


def register_loan_with_input():

    print("\nRegister new loan")
    try:
        lånernr = int(input("Enter borrower number: ").strip())
        isbn = input("Enter ISBN: ").strip()
        eksnr = int(input("Enter copy number: ").strip())
        utlånsdato = input("Enter loan date (YYYY-MM-DD): ").strip()

        success, message = register_loan(lånernr, isbn, eksnr, utlånsdato)
        print("\nResult:", message)

    except ValueError:
        print("\nError: Invalid input. Borrower number and copy number must be numbers.")
    except Exception as e:
        print(f"\nError: {str()}")



if __name__ == "__main__":
    register_loan_with_input()
