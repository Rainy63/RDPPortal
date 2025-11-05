from django import forms


class SearchForm(forms.Form):
    q = forms.CharField(widget=forms.TextInput(attrs={"class":"form-control me-2"}))