from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np


app = Flask(__name__)


# Load the trained model
model = joblib.load('model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict1', methods=['POST'])
def predict():
    try:
        years_experience = float(request.form['years_experience'])
        prediction = model.predict(np.array([[years_experience]]))
        output = round(prediction[0], 2)
        return render_template('index.html', prediction_text=f'Estimated Salary: ${output}')
    except Exception as e:
        return render_template('index.html', prediction_text=f'Error: {e}')

@app.route('/api/predict', methods=['POST'])
def api_predict():
    data = request.get_json(force=True)
    years_experience = float(data['years_experience'])
    prediction = model.predict(np.array([[years_experience]]))
    output = round(prediction[0], 2)
    return jsonify({'predicted_salary': output})

if __name__ == '__main__':
    app.run(debug=True)



