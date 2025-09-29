from django import forms
from django.core import validators
from .models import Teacher
# django's form 

# Adding custom Validations for the Fields
def starts_S(value):
    if value[0] !='s' and value[0] !='S':
        raise forms.ValidationError("Name Should statrs with s")

# class TeachersForm(forms.Form):
#     Name=forms.CharField(validators=[validators.MaxLengthValidator(10),starts_S],min_length=3,label="Your Name",label_suffix="",error_messages={"required": "This field is required","min_length":"Your Name Must Contains at least 3 letter"},widget=forms.TextInput(attrs={'class':'form-control'}))

#     Email=forms.EmailField(label="Your Email",label_suffix="",required=False,help_text="We Accpet @gmail.com only",widget=forms.EmailInput(attrs={'placeholder':'Enter your Email','class':'form-control'}),validators=[starts_S])

#     Phone_number=forms.IntegerField(label="Your Phone Number",label_suffix="",widget=forms.NumberInput(attrs={'class':'form-control'}))

#     bio=forms.CharField(widget=forms.Textarea(attrs={'rows':'3','placeholder':'Enter the bio','class':'form-control'}))

#     # def clean(self):
#     #     cleaned_data= super().clean()
#     #     name=self.cleaned_data['Name']
#     #     email=self.cleaned_data['Email']

#     #     if name[0] !='s' and name[0] !='S':
#     #         raise forms.ValidationError("Name Should statrs with s")
#     #     if email[0] != 's' and name[0]!='S':
#     #         raise forms.ValidationError('Email Should stats with s')
#     #     return cleaned_data

#  Model Form 

class TeachersForm(forms.ModelForm):
    name=forms.CharField(validators=[validators.MaxLengthValidator(10),starts_S],min_length=3,label="Your Name",label_suffix="",error_messages={"required": "This field is required","min_length":"Your Name Must Contains at least 3 letter"},widget=forms.TextInput(attrs={'class':'form-control'}))

    email=forms.EmailField(label="Your Email",label_suffix="",required=False,help_text="We Accpet @gmail.com only",widget=forms.EmailInput(attrs={'placeholder':'Enter your Email','class':'form-control'}),validators=[starts_S])
    class Meta:
        model=Teacher
        fields="__all__"
        # exclude=['email']
        labels={
            'name':'Your Name',
            'email':'Email',
            'phno':'Phone Number',
            'boi':'Your Details'
        }

        widgets={
            'phno':forms.NumberInput(attrs={'class':'form-control'}),
            'boi':forms.Textarea(attrs={'class':'form-control'})
        }

        help_texts={
            'email':'We Accept @gmail.com Only'
        }

        error_messages={
            'name':{
                'required':'Name field is Required'
            },
            'email':{
                'invalid':'Your input is invalid,Pls Enter Valid Email'
            }
        }