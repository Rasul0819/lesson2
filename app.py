from flask import Flask,render_template,request,redirect
import sqlite3


def connect_db():
    my_db = sqlite3.connect('example.db')
    
    return my_db
# cursor.execute('''
# CREATE TABLE IF NOT EXISTS misali(
# id INTEGER PRIMARY KEY AUTOINCREMENT,
# tovar TEXT NOT NULL,
# price INTEGER NOT NULL,
# magliwmat TEXT NOT NULL)
# ''')

def add_to_db(name,price,info):
    cursor = connect_db()
    cursor.execute('''
INSERT INTO misali(tovar,price,magliwmat)
VALUES(?,?,?)
''',(name,price,info))
    cursor.commit()
    
app = Flask(__name__)

#vercel baza bomaydi
#railway, render - ........... pythonanywhere.

#GET - aliw
#POST - saliw
#PUT/PATCH - ozgertiw
#DELETE - oshiriw

@app.route('/')
def homepage():
    datas = ['Rasul','Guldana','PEriza','Shaxlo','Roza','ADilbek','Timur']
    return render_template('home.html',datas=datas)

@app.route('/about')
def aboutpage():
    return render_template('about.html')


@app.route('/add_product',methods=['GET','POST'])
def add_pr():
    if request.method=='POST':
    
        tovar = request.form.get('tovar')
        price = request.form.get('price')
        info = request.form.get('magliwmat')
        print(tovar,price,info)
        add_to_db(name=tovar,price=price,info=info)
        return redirect('/')
    return render_template('add.html')



if __name__=='__main__':
    app.run(debug=True)