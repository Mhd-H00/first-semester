from flask import Blueprint, request, render_template, redirect, url_for
from models.loan import Loan
from database.db_config import db_session

loan_routes = Blueprint('loan_routes', __name__)

@loan_routes.route('/loans', methods=['GET'])
def view_loans():
    loans = db_session.query(Loan).all()
    return render_template('view_loans.html', loans=loans)

@loan_routes.route('/loans/add', methods=['GET', 'POST'])
def add_loan():
    if request.method == 'POST':
        book_title = request.form['book_title']
        borrower_name = request.form['borrower_name']
        loan_date = request.form['loan_date']
        new_loan = Loan(book_title=book_title, borrower_name=borrower_name, loan_date=loan_date)
        db_session.add(new_loan)
        db_session.commit()
        return redirect(url_for('loan_routes.view_loans'))
    return render_template('add_loan.html')

@loan_routes.route('/loans/edit/<int:loan_id>', methods=['GET', 'POST'])
def edit_loan(loan_id):
    loan = db_session.query(Loan).get(loan_id)
    if request.method == 'POST':
        loan.book_title = request.form['book_title']
        loan.borrower_name = request.form['borrower_name']
        loan.loan_date = request.form['loan_date']
        db_session.commit()
        return redirect(url_for('loan_routes.view_loans'))
    return render_template('edit_loan.html', loan=loan)

@loan_routes.route('/loans/delete/<int:loan_id>', methods=['POST'])
def delete_loan(loan_id):
    loan = db_session.query(Loan).get(loan_id)
    db_session.delete(loan)
    db_session.commit()
    return redirect(url_for('loan_routes.view_loans'))