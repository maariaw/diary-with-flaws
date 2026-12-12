from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from .models import DiaryPage
from datetime import date
# A09:2021 – Security Logging and Monitoring Failures
# import logging

# logger = logging.getLogger(__name__)

def viewDiary(request):
    all_pages = DiaryPage.objects.filter(owner=request.user).order_by('-date')
    for page in all_pages:
        page.content = page.content[:20]
        print(page.content)
    return render(request, 'diaryapp/browse.html', {'diarypages': all_pages})

def viewDiaryPage(request, diarypage_id):
    diarypage = get_object_or_404(DiaryPage, pk=diarypage_id)
    # A01:2021 – Broken Access Control
    # if DiaryPage.owner != request.user:
    #     return HttpResponseForbidden("This is not your diary page!")

    return render(request, 'diaryapp/page.html', {'diarypage': diarypage})

def addDiaryPage(request):
    # A09:2021 – Security Logging and Monitoring Failures
    # if request.user.id == None:
    #     logger.warning("There's no user attached to request")
    content = request.GET.get('content', '')
    date = request.GET.get('date', '')
    if not date:
        newDiaryPage = DiaryPage.objects.create(owner=request.user, content=content)
    else:
        newDiaryPage = DiaryPage.objects.create(owner=request.user, content=content, date=date)
    newDiaryPage.save()
    # Missing csrf protection
    # if request.method == 'POST':
    #     content = request.POST.get('content', '')
    #     date = request.POST.get('date', '')
        # if not date:
        #     newDiaryPage = DiaryPage.objects.create(owner=request.user, content=content)
        # else:
        #     newDiaryPage = DiaryPage.objects.create(owner=request.user, content=content, date=date)
        # newDiaryPage.save()
    return redirect('/')

@login_required
def index(request):
    today_pages = DiaryPage.objects.filter(owner=request.user).filter(date=date.today())
    return render(request, 'diaryapp/index.html', {'diarypages': today_pages})
