from flask import Flask,render_template,request
from flask_mysqldb import MySQL
app=Flask(__name__)

app.config["MYSQL_HOST"]='localhost'
app.config["MYSQL_ROOT"]="root"
app.config["MYSQL_pASSWORD"]=""
app.config["MYSQL_DB"]="flaskdb"

mysql=MySQL(app)

@app.route("/")
def form():
    return render_template("form1.html")

@app.route("/Add", Methods=['POST'])
def add():
    if request.method=="POST":
        nm=request.form["t1"]
        age=request.form["t2"]
        gender=request.form["t3"]
        cur=mysql.connection.cursor()
        cur.execute("INSERT INTO person('name','age','gender') VALUES(%s,%s,%s)",(nm,age,gender))
        mysql.connection.commit()
        cur.close()
        return " Person's Record Inserted Successfully"
@app.route("/show")
def show():
    cur=mysql.connection.cursor()
    cur.execute("SELECT * FROM person")
    data=cur.fetchall()
    cur.close()
    return render_template("show.html",info=data)
