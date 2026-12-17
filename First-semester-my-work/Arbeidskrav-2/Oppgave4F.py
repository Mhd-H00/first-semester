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
            return connection
    except Error:
        print(f"Failed to connect to database")
        return None


def show_borrower_history(lnr):
    try:
        lnr = int(lnr)
    except ValueError:
        print("Invalid borrower number. Must be a number.")
        return

    connection = connect_to_database()
    if not connection:
        print("Failed to connect to ga_bibliotek.")
        return

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
                       SELECT CONCAT(Fornavn, ' ', Etternavn) AS navn, Adresse
                       FROM ga_bibliotek.låner
                       WHERE LånerNr = %s
                       """, (lnr,))
        row = cursor.fetchone()
        if not row:
            print(f"Borrower with number {lnr} was not found.")
            return

        navn = row['navn']
        adresse = row['Adresse']
        print(f"Borrower: {navn}\nAddress: {adresse}\n")


        cursor.execute("""
                       SELECT b.Tittel, b.Forfatter, u.Utlånsdato, u.Levert
                       FROM ga_bibliotek.utlån u
                                JOIN ga_bibliotek.bok b ON u.ISBN = b.ISBN
                       WHERE u.LånerNr = %s
                       ORDER BY u.Utlånsdato
                       """, (lnr,))
        loans = cursor.fetchall()

        if not loans:
            print("Nothing for this borrower.")
            return

        print("Loan for this borrower:")
        for idx, loan in enumerate(loans, start=1):
            tittel = loan['Tittel']
            forfatter = loan['Forfatter']
            dato = loan['Utlånsdato']
            levert = loan['Levert']
            status = "levert" if levert else "utlånt"
            print(f"  {idx}. '{tittel}' av {forfatter} — dato: {dato} — {status}")

    except Error as e:
        print(f"Database error: {e}")
    finally:
        connection.close()


def show_borrower_history_with_input():
    print("\n=== Show Borrower History ===")
    try:
        lnr = int(input("Enter borrower number (Lnr): ").strip())
        show_borrower_history(lnr)
    except ValueError:
        print("\nError: Invalid input. Borrower number must be a number.")
    except Exception as e:
        print(f"\nError: {str(e)}")


if __name__ == '__main__':
    show_borrower_history_with_input()