from django.shortcuts import render,redirect
from .forms import VoterRegisterationForm
from .forms import VoteForm
from .models import Candidate,Vote,Voter
from django.contrib.auth.decorators import login_required,user_passes_test
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.contrib import messages
from datetime import datetime


@login_required 
@staff_member_required

def register_user(request):
    if request.method=='POST':
        form=VoterRegisterationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Registered successfully. Please log in.")
            return redirect('thank_you')
    else:
        form=VoterRegisterationForm()
    return render(request,'register.html',{'form':form})

def thank_you(request):
    return render(request,'thank_you.html')

def home(request):
    return render(request,'home.html')

def results_dashboard(request):
    results = Candidate.objects.annotate(vote_count=Count('vote'))
    return render(request, 'results_dashboard.html', {'results': results})

def results_view(request):
    results = Candidate.objects.annotate(total_votes=Count('vote'))
    return render(request, 'results.html', {'results': results})


@login_required
def vote_view(request):
    try:
        voter = request.user.voter
    except Voter.DoesNotExist:
        return render(request, 'not_voter.html')  # Optional handling

    user_has_voted = voter.has_voted  # Boolean field

    if user_has_voted:
        return redirect('already_voted')  # Already voted page

    if request.method == 'POST' and not user_has_voted:
        form = VoteForm(request.POST)
        if form.is_valid():
            vote = form.save(commit=False)
            vote.voter = voter
            vote.save()
            voter.has_voted = True
            voter.save()
            messages.success(request, "🎉 Thank you for voting! 🎊")
            return redirect('vote_success')  # Success page
    else:
        form = VoteForm()

    candidate = Candidate.objects.first()  # Show one candidate (you can loop too)

    return render(request, 'vote.html', {
        'form': form,
        'candidate': candidate,
        'user_has_voted': user_has_voted
    })

@login_required
def already_voted_view(request):
    return render(request, 'already_voted.html')

def vote_success(request):
    return render(request, 'vote_success.html')

def not_voter_view(request):
    return render(request, 'not_voter.html')

def custom_logout(request):
    logout(request)
    return redirect('login')

@user_passes_test(lambda u: u.is_staff or u.is_superuser)
def admin_dashboard(request):
    total_voters = Voter.objects.count()
    total_candidates = Candidate.objects.count()
    votes_cast = Voter.objects.filter(has_voted=True).count()

    context = {
        'total_voters': total_voters,
        'total_candidates': total_candidates,
        'votes_cast': votes_cast,
    }
    return render(request, 'admin_dashboard.html', context)



def home(request):
    return render(request, 'home.html', {'year': datetime.now().year})
