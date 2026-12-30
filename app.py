from flask import Flask , render_template , redirect , request

app = Flask(__name__)

# @app.route("/")
# def hello_world():
#     return "<p>test</p>"

setData = []

@app.route("/")
def hello_world():
    return render_template("index.html" , setData = setData)

@app.route("/contact")
def contactFunction():
    return "Contact"

@app.route("/addData")
def createData():
   
   name = request.args.get("name")
   surname = request.args.get("surname")
   contact = request.args.get("contact")
   dic = {"name" : name , "surname" : surname,"contact" : contact}
#    print(dic)
   setData.append(dic)

   return redirect("/")
