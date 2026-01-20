from flask import Flask  , render_template , redirect , request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

#creating a database using slqalchemy  
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///notes.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Note(db.Model):
    sno = db.Column(db.Integer , primary_key = True)
    title = db.Column(db.String(200) , nullable = False)
    desc = db.Column(db.String(500) , nullable = False)

    def __repr__(self):
        return f"{self.sno} - {self.title} - {self.desc}"
    
    
@app.route("/" , methods = ['POST','GET'])
def hello():
    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['desc']
        notes = Note(title = title , desc = desc)
        db.session.add(notes)
        db.session.commit()
        return redirect("/")
    
    allnote = Note.query.all()
    return render_template("index.html" , allnote = allnote )



@app.route("/update/<int:sno>" , methods=['POST','GET'])
def update(sno):
    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['desc']
        
        note = Note.query.filter_by(sno = sno).first()
        note.title = title 
        note.desc = desc 
        
        db.session.add(note)
        db.session.commit()
        return redirect("/")
    
    note = Note.query.filter_by(sno = sno).first()
    return render_template("update.html",note  = note )


@app.route("/delete/<int:sno>")
def delete(sno):
    note = Note.query.filter_by(sno = sno).first()
    db.session.delete(note)
    db.session.commit()
    return redirect("/")



if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        
    app.run(debug=True)
    
    
    
