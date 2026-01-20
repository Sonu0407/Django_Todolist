from django import forms

class Task_Details_form(forms.Form):
    Task_name = forms.CharField(label="Task name", max_length=100)
    Description = forms.CharField(label="Description", max_length=500)
    Status = forms.BooleanField(label= "Status", required=False)