from django.contrib.auth.forms import UserCreationForm,AuthenticationForm,UsernameField
from django.contrib.auth.models import User
from django import forms

# user creation form is a model form that's why we are using the meta class
class RegisterForm(UserCreationForm):
    email = forms.CharField(required=True,widget=forms.EmailInput(attrs={'class':'form-control'}))
    first_name=forms.CharField(required=True,widget=forms.TextInput(attrs={'class':'form-control'}))
    last_name=forms.CharField(required=True,widget=forms.TextInput(attrs={'class':'form-control'}))
    password1= forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))
    password2= forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))
    class Meta:
        model=User
        fields=['username','first_name','last_name','email','password1','password2']
        widgets={
            'username':forms.TextInput(attrs={'class':'form-control'})
        }

class LoginForm(AuthenticationForm):
    # authentication form is djano form so not neceesory to implement the meta class
    # usernameField use to make originality of the authentication form is more flexible then the charfield it has some validation for the username as well as using of strip key in wigts it remove uneccessory space in given input. it is the right choice to mae   
    username=UsernameField(widget=forms.TextInput(attrs={'class':'form-control','placeholder':'username','autofocus':True}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','placeholder':'password'}))