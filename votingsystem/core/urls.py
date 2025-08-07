from django.urls import path
from . import views
from . import api_views
from .views import custom_logout
from django.contrib.auth import views as auth_views

urlpatterns= [
    
    path('register/',views.register_user,name='register'),
    path('thank_you/',views.thank_you,name='thank_you'),
    path('', views.home, name='home'),
    path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),
    path('logout/', custom_logout, name='logout'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('vote/', views.vote_view, name='vote'),
    path('password_reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    path('admin/results/', views.results_dashboard, name='results_dashboard'),
    path('results/', views.results_view, name='results'),
    path('already-voted/', views.already_voted_view, name='already_voted'),
    path('vote-success/', views.vote_success, name='vote_success'),
    path('not-voter/', views.not_voter_view, name='not_voter'),
    path('api/vote/status/', api_views.vote_status, name='vote_status'),
    path('api/vote/submit/', api_views.submit_vote, name='submit_vote'),
    path('api/vote/results/', api_views.live_results, name='live_results'),

    


]


