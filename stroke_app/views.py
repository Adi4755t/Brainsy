import os
import joblib
import numpy as np
import pandas as pd
from django.shortcuts import render
from .forms import StrokeForm

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load model, encoders, and feature names once when the module loads
model = joblib.load(os.path.join(BASE_DIR, "model_files/stroke_rf_model.pkl"))
encoders = joblib.load(os.path.join(BASE_DIR, "model_files/stroke_encoders.pkl"))
feature_names = joblib.load(os.path.join(BASE_DIR, "model_files/stroke_features.pkl"))

def predict_stroke(request):
    if request.method == 'POST':
        form = StrokeForm(request.POST)
        if form.is_valid():
            input_data = []

            # Build input in exact order of features
            for feature in feature_names:
                if feature in encoders:  # categorical feature
                    val = form.cleaned_data[feature]
                    # Encode categorical value safely
                    encoded_val = encoders[feature].transform([val.strip().lower()])[0]
                    input_data.append(encoded_val)
                else:  # numerical feature
                    input_data.append(form.cleaned_data[feature])

            # Create DataFrame with feature names as columns
            final_input_df = pd.DataFrame([input_data], columns=feature_names)

            # Predict
            prediction = model.predict(final_input_df)[0]
            probability = model.predict_proba(final_input_df)[0][1]

            # Risk interpretation
            if probability > 0.75:
                risk = "High Risk of Stroke"
            elif probability > 0.4:
                risk = "Medium Risk of Stroke"
            else:
                risk = "Low Risk of Stroke"

            return render(request, 'stroke_app/predict.html', {
                'prediction': prediction,
                'risk': risk,
                'probability': f"{probability:.2f}"
            })
    else:
        form = StrokeForm()

    return render(request, 'stroke_app/predict.html', {'form': form})
