from django import forms
from .models import Destination
from .models import DestinationImage


from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class DestinationImageForm(forms.ModelForm):
    class Meta:
        model = DestinationImage
        fields = ['destination', 'image']

class DestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields = ['place_name', 'weather', 'state', 'district', 'description', 'google_map_link']
