class Loan:
    def __init__(self, id, book_title, borrower_name, loan_date):
        self.id = id
        self.book_title = book_title
        self.borrower_name = borrower_name
        self.loan_date = loan_date

    def save(self):
        # Code to save the loan entry to the database
        pass

    def update(self, book_title=None, borrower_name=None, loan_date=None):
        # Code to update the loan entry in the database
        if book_title:
            self.book_title = book_title
        if borrower_name:
            self.borrower_name = borrower_name
        if loan_date:
            self.loan_date = loan_date
        pass

    def delete(self):
        # Code to delete the loan entry from the database
        pass

    @classmethod
    def get_all_loans(cls):
        # Code to retrieve all loan entries from the database
        pass

    @classmethod
    def get_loan_by_id(cls, loan_id):
        # Code to retrieve a loan entry by its ID from the database
        pass