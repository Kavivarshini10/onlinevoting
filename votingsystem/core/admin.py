# core/admin.py

from django.contrib import admin
from .models import Candidate, Voter, Vote

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('name', 'party')
    search_fields = ['name']  # Required for autocomplete_fields

@admin.register(Voter)
class VoterAdmin(admin.ModelAdmin):
    list_display = ('user', 'has_voted')
    search_fields = ['user__username']  # To make searching easier in admin

@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('voter', 'candidate')
    autocomplete_fields = ['voter', 'candidate']  # Enables dropdown search
