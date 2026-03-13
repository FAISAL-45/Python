from flask import Flask,render_template,request,redirect,url_for
app=Flask(__name__)
@app.route('/basic')
def basic() :
    return "<html> <h1> flask framework integrated with html</h1></html>"
@app.route("/index",methods=['GET'])
def advance() :
    return render_template("index.html")
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/form",methods=['GET','POST'])
def form():
    if request.method=='POST':
        name=request.form["name"]
        return f"hello {name}"
    return render_template("form.html")


@app.route('/submit',methods=['GET','POST'])
def submit():
    total_score=0
    if request.method=="POST":
     subject1=float(request.form['subject1'])
     subject2=float(request.form['subject2'])
     subject3=float(request.form['subject3'])
     subject4=float(request.form['subject4'])

    total_score=(subject1+subject2+subject3+subject4)/4
    return redirect(url_for('submit'))

if __name__=="__main__":
    app.run(debug=True)