from flask import Flask

app = Flask(__name__)

# Home route shows usage info
@app.route("/")
def home():
    return """
    <h2>BMI Calculator</h2>
    <p>Usage: Go to <b>/bmi/&lt;weight&gt;/&lt;height&gt;</b></p>
    <p>Example: <i>/bmi/70/1.75</i> → Calculates BMI for 70kg, 1.75m</p>
    <hr>
    """

# BMI calculation route
@app.route("/bmi/<float:weight>/<float:height>")
def bmi(weight, height):
    bmi_value = round(weight / (height * height), 2)

    # Category logic
    if bmi_value < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi_value < 24.9:
        category = "Normal weight"
    elif 25 <= bmi_value < 29.9:
        category = "Overweight"
    else:
        category = "Obese"

    return f"""
    <h2>Your BMI Result</h2>
    <p><b>BMI Value:</b> {bmi_value}</p>
    <p><b>Category:</b> {category}</p>
    <hr>
    <p><a href='/'>Back to Home</a></p>
    """

if __name__ == "__main__":
    app.run(debug=False)
