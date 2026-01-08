from django import forms
from testapp.models import UserProfile

class UserProfileForm(forms.ModelForm):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]

    SKILLS_CHOICES = [
        ('Python', 'Python'),
        ('Django','Django'),
        ('HTML', 'HTML'),
    ]

    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        widget=forms.RadioSelect

    )
    skills = forms.MultipleChoiceField(
        choices=SKILLS_CHOICES,
        widget=forms.CheckboxSelectMultiple

    )

    class Meta:
        model = UserProfile
        fields = '__all__'
        widgets = {
            'username':forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'Enter username'

            }),
            'password':forms.PasswordInput(attrs={
                'class':'form-control',
                
                

            }),
            'about':forms.TextInput(attrs={
                'class':'form-control',
                'rows':3

            }),
            'dob':forms.DateInput(attrs={
                'class':'form-control',
                'type':'date'

            }),
        }
