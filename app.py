from flask import Flask,render_template

app = Flask(__name__)

@app.route('/')
def homepage():
    datas = ['Rasul','Guldana','PEriza','Shaxlo','Roza','ADilbek','Timur']
    return render_template('home.html',datas=datas)

@app.route('/about')
def aboutpage():
    return render_template('about.html')

if __name__=='__main__':
    app.run(debug=True)