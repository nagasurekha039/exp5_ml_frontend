from flask import Flask, request, jsonify, render_template
import pickle
import numpy as np
import os

app = Flask(__name__)

# Load models with error handling and fallback
try:
    model = None
    feature_names = None
    target_names = None
    
    # Try to load model files
    if os.path.exists('iris_logistic_regression.pkl'):
        with open('iris_logistic_regression.pkl', 'rb') as f:
            model = pickle.load(f)
    
    if os.path.exists('feature_names.pkl'):
        with open('feature_names.pkl', 'rb') as f:
            feature_names = pickle.load(f)
    else:
        feature_names = ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']
    
    if os.path.exists('target_names.pkl'):
        with open('target_names.pkl', 'rb') as f:
            target_names = pickle.load(f)
    else:
        target_names = ['setosa', 'versicolor', 'virginica']
    
    print("✅ All files loaded successfully!")
    
except Exception as e:
    print(f"⚠️ Warning: {e}")
    print("Using fallback data...")
    model = None
    feature_names = ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']
    target_names = ['setosa', 'versicolor', 'virginica']

@app.route('/')
def home():
    return render_template('predict.html',
                          feature_names=feature_names,
                          target_names=target_names)

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data received'}), 400
        
        features = data.get('features')
        if not features or len(features) != 4:
            return jsonify({'error': 'Expected 4 features'}), 400
        
        # Convert to numpy array
        features_array = np.array([features], dtype=np.float64)
        
        # Make prediction
        if model is not None:
            prediction = model.predict(features_array)
            prediction_index = int(prediction[0])
            predicted_class = target_names[prediction_index]
            
            # Get probabilities if available
            prob_dict = None
            if hasattr(model, 'predict_proba'):
                probabilities = model.predict_proba(features_array)[0]
                prob_dict = {
                    target_names[i]: float(probabilities[i])
                    for i in range(len(target_names))
                }
        else:
            # Fallback rule-based prediction
            petal_length = features[2]
            petal_width = features[3]
            
            if petal_length < 2.0:
                predicted_class = 'setosa'
                prediction_index = 0
            elif petal_length < 5.0:
                predicted_class = 'versicolor'
                prediction_index = 1
            else:
                predicted_class = 'virginica'
                prediction_index = 2
            
            prob_dict = None
        
        response = {
            'prediction': predicted_class,
            'prediction_index': prediction_index,
            'input_features': {
                feature_names[i]: float(features[i])
                for i in range(4)
            },
            'probabilities': prob_dict
        }
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("=" * 50)
    print("🌸 IRIS FLOWER PREDICTOR STARTING...")
    print("=" * 50)
    print(f"Features: {feature_names}")
    print(f"Classes: {target_names}")
    print(f"Model loaded: {'✅ YES' if model else '⚠️ FALLBACK'}")
    print("\n📱 Open: http://127.0.0.1:5000")
    print("🔍 Test: http://127.0.0.1:5000/health")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)
