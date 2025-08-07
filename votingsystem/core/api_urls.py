from django.urls import path
from .api_views import  vote_status, live_results,submit_vote,candidate_list
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('api/candidates/', candidate_list, name='candidate-list'),
    path('api/vote/submit/', submit_vote, name='submit-vote'),    
    
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/vote/status/', vote_status, name='api-vote-status'),
    path('api/results/', live_results, name='api-live-results'),
]
