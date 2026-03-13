from flask import Flask,render_template,request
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




# BUILDING URL DYNAMICALLY
@app.route('/success/<int:score>')
def success(score):
    # Ensure that the score is treated as an integer
    if isinstance(score, str):
        score = int(score)  # Convert to int if needed

    # Determine if the score passes or fails
    if score >= 50:
        res = "PASSED"
    else:
        res = "FAILED"

    # Pass result to the template
    return render_template('result.html', result=res)

# FOR CONDITION
@app.route('/successfor/<int:score>')
def success1(score):
    res=""
    if score>=50:
        res="PASSED"
    else:
        res="FAILED"
    expr={'score':score,'result':res}
    return render_template('result1.html',result=expr)


# IF CONDITION
@app.route('/successif/<int:score>')
def success2(score):
    return render_template('result2.html',results=score)

if __name__=="__main__":
    app.run(debug=True)


