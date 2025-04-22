from flask_sqlalchemy import SQLAlchemy
from flask import Flask, render_template, request, redirect, url_for

'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

app = Flask(__name__)

##CREATE DATABASE
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///new-books-collection.db"

#Optional: But it will silence the deprecation warning in the console.
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Books(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(250), nullable=False)
    author = db.Column(db.String(250), nullable=False)
    rating = db.Column(db.Float, nullable=False)

    # Optional: this will allow each book object to be identified by its title when printed.
    def __repr__(self):
        return f'<Title {self.title}>'

@app.route('/')
def home():
    all_books = db.session.query(Books).all()
    print(all_books)
    return render_template('index.html', books = all_books)

@app.route("/add", methods=["GET","POST"])
def add():
    if request.method == "POST":
        book = Books(title=request.form['title'],author=request.form['author'],rating=request.form['rating'])
        db.session.add(book)
        db.session.commit()

        return redirect(url_for('home'))

    else:
        return render_template('add.html')

    db.create_all()

@app.route("/edit", methods=["GET","POST"])
def edit():
    if request.method == "POST":
        # Update the record:
        book_id = request.form.get('id')
        new_rating = float(request.form['rating'])
        book_to_update = Books.query.get(book_id)
        if book_to_update:
            book_to_update.rating = new_rating
            db.session.commit()

        return redirect(url_for('home'))

    else:
        book_id = request.args.get('id')
        book = Books.query.get(book_id)
        if book:
            return render_template('edit.html', book=book)

        return "Book not found,", 404

@app.route("/delete", methods=["GET","POST"])
def delete():
    book_id = request.args.get('id')
    book_to_delete = Books.query.get(book_id)
    print(book_to_delete)
    if book_to_delete:
        db.session.delete(book_to_delete)
        db.session.commit()
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)

