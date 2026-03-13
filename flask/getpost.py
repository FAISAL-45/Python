from flask import Flask,render_template,request
app=Flask(__name__)
@app.route("/basic")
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
if __name__=="__main__":
    app.run(debug=True)