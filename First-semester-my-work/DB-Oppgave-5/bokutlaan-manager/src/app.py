from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# Configure Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://username:password@localhost/bokutlaan'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define Loan Model
class Loan(db.Model):
    __tablename__ = 'bokutlaan'
    laanid = db.Column(db.Integer, primary_key=True)
    eksemplarid = db.Column(db.Integer)
    laanedato = db.Column(db.DateTime)
    innlevert = db.Column(db.DateTime)
    forlenget = db.Column(db.Integer)

# Routes
@app.route('/')
def index():
    loans = Loan.query.all()
    return render_template('index.html', loans=loans)

@app.route('/add', methods=['GET', 'POST'])
def add_loan():
    if request.method == 'POST':
        new_loan = Loan(
            eksemplarid=request.form['eksemplarid'],
            laanedato=datetime.strptime(request.form['laanedato'], '%Y-%m-%d'),
            forlenget=request.form['forlenget']
        )
        db.session.add(new_loan)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_loan.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_loan(id):
    loan = Loan.query.get_or_404(id)
    if request.method == 'POST':
        loan.eksemplarid = request.form['eksemplarid']
        loan.laanedato = datetime.strptime(request.form['laanedato'], '%Y-%m-%d')
        loan.forlenget = request.form['forlenget']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('edit_loan.html', loan=loan)

@app.route('/delete/<int:id>')
def delete_loan(id):
    loan = Loan.query.get_or_404(id)
    db.session.delete(loan)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)