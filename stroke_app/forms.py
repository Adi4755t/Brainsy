# stroke_app/forms.py
from django import forms

class StrokeForm(forms.Form):
    gender = forms.ChoiceField(choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')])
    age = forms.FloatField()
    hypertension = forms.ChoiceField(choices=[(0, 'No'), (1, 'Yes')])
    heart_disease = forms.ChoiceField(choices=[(0, 'No'), (1, 'Yes')])
    ever_married = forms.ChoiceField(choices=[('No', 'No'), ('Yes', 'Yes')])
    work_type = forms.ChoiceField(choices=[('Private', 'Private'), ('Self-employed', 'Self-employed'), ('Govt_job', 'Govt_job'), ('children', 'children'), ('Never_worked', 'Never_worked')])
    residence_type = forms.ChoiceField(choices=[('Urban', 'Urban'), ('Rural', 'Rural')])
    avg_glucose_level = forms.FloatField()
    bmi = forms.FloatField()
    smoking_status = forms.ChoiceField(choices=[('formerly smoked', 'formerly smoked'), ('never smoked', 'never smoked'), ('smokes', 'smokes'), ('Unknown', 'Unknown')])
