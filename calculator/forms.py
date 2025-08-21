from django import forms

class MarksForm(forms.Form):
    subject1 = forms.IntegerField(label="Subject 1")
    subject2 = forms.IntegerField(label="Subject 2")
    subject3 = forms.IntegerField(label="Subject 3")
    subject4 = forms.IntegerField(label="Subject 4")
    subject5 = forms.IntegerField(label="Subject 5")
