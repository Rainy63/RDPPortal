from django import forms


class LoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={"class":"form-control"}), label='Логин')
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={"class":"form-control"}), )
