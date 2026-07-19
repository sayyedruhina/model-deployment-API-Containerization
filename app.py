from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Model Deployment API is Running!"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    return jsonify({
        "message": "Prediction Successful",
        "input": data,
        "prediction": "Cat"
    })

if __name__ == '__main__':
    app.run(debug=True)