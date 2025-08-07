from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Voter, Vote

# Voter Registration Form using Django's User model
class VoterRegisterationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']  # Using built-in User fields

# Form for casting a vote
class VoteForm(forms.ModelForm):
    class Meta:
        model = Vote
        fields = ['candidate']  # Only choosing a candidate
