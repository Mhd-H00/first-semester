import mysql.connector
from mysql.connector import Error

def connect_to_database():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="YOUR_DB_PASSWORD",
            database="ga_bibliotek"
        )
        if connection.is_connected():
            print("Connected to ga-bibliotek")
            return connection
    except Error:
        print(f"Failed to connect to database")
        return None


def return_book(loan_nr):
    connection = connect_to_database()
    if not connection:
        return False, "Failed to connect to ga_bibliotek."

    try:
        cursor =connection.cursor()
        params = (loan_nr,)
        cursor.execute("SELECT COUNT(1) From ga_bibliotek.utlån where UtlånsNr=%s", params)

        loan_exist = cursor.fetchone()[0]
        if loan_exist == 0:
            return False, f"Loan not found: UtlånsNr{loan_nr}"

        update_sql = "UPDATE ga_bibliotek.utlån SET Levert=1 WHERE UtlånsNr=%s;"
        cursor.execute(update_sql, (loan_nr,))
        connection.commit()
        return True, f"Book marked as returned for loan number: {loan_nr}"
    except Error as e:
        connection.rollback()
        return False, f"Error returning book: {e}"
    finally:
        connection.close()

def return_book_with_input():

    print("\nReturn book")

    try:
        loan_nr = int(input("Enter loan number: ").strip())
        success, message = return_book(loan_nr)
        print("\nResult:", message)
    except ValueError:
        print("\nError: Invalid input. Loan number must be a number.")
    except Exception as e:
        print(f"\nError: {str(e)}")


if __name__ == "__main__":
    return_book_with_input()
