from flask  import Flask, render_template,url_for
app=Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")
    # return 'hello world <a href="/about">about us </a> '
   

@app.route("/about")
def about():
    return render_template("about.html")
    
    # return "<h2>about us</h2>"



app.run(debug=True)
