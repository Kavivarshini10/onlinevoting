from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Vote, Candidate
from .serializers import CandidateSerializer

# ✅ Vote status API
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def vote_status(request):
    try:
        voter = request.user.voter
        has_voted = Vote.objects.filter(voter=voter).exists()
        return Response({'has_voted': has_voted})
    except:
        return Response({'error': 'Voter profile not found.'}, status=400)

# ✅ Live results API
@api_view(['GET'])
def live_results(request):
    results = Candidate.objects.all().values('name', 'votes')
    return Response(list(results))

# ✅ Submit vote API (Function-based)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_vote(request):
    try:
        voter = request.user.voter
        if Vote.objects.filter(voter=voter).exists():
            return Response({'error': 'You have already voted.'}, status=400)
        
        candidate_id = request.data.get('candidate_id')
        candidate = Candidate.objects.get(id=candidate_id)

        Vote.objects.create(voter=voter, candidate=candidate)
        candidate.votes += 1
        candidate.save()

        return Response({'success': 'Vote submitted successfully.'})

    except Candidate.DoesNotExist:
        return Response({'error': 'Candidate not found.'}, status=404)
    except Exception as e:
        return Response({'error': str(e)}, status=500)


@api_view(['GET'])
def candidate_list(request):
    candidates = Candidate.objects.all()
    serializer = CandidateSerializer(candidates, many=True)
    return Response(serializer.data)