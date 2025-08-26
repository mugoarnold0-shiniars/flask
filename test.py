from flask import *



# Below we create an application based on flask
app = Flask(__name__)

# create a route
@app.route("/api/home")
def home():
    return jsonify({"Message":"Welcome to API home route"})

# calculation route
@app.route("/api/calc",methods=["POST"])
def calculation():
    if request.method == "POST" :
        number1 = request.form["number1"]
        number2 = request.form["number2"]
        sum = int(number1) + int(number2)
        return jsonify("the answer is:",sum)
    #  create a route (api/area)that will enable you to calculate the area  of a rectangle ehose length is 45cm and width is 20cm
@app.route("/api/area" ,methods=["POST"]) 
def calculator():
    if request.method == "POST":
        number1 =request.form["number1"]
        number2 = request.form["number2"]
        product = int(number1)* int(number2)
        return jsonify("The area is:",product)



# run applicotion
app.run(debug=True)
