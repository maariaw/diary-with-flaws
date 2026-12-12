from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, Http404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from .models import DiaryPage
from datetime import date

def sortByDate(diarypage):
    return diarypage['date']

def viewDiary(request):
    all_pages = DiaryPage.objects.filter(owner=request.user).order_by('-date')
    for page in all_pages:
        page.content = page.content[:20]
        print(page.content)
    
    return render(request, 'diaryapp/browse.html', {'diarypages': all_pages})

def viewDiaryPage(request, diarypage_id):
    diarypage = get_object_or_404(DiaryPage, pk=diarypage_id)
    return render(request, 'diaryapp/page.html', {'diarypage': diarypage})

def addDiaryPage(request):
    if request.method == 'POST':
        content = request.POST.get('content', '')
        date = request.POST.get('date', '')
        if not date:
            newDiaryPage = DiaryPage.objects.create(owner=request.user, content=content)
        else:
            newDiaryPage = DiaryPage.objects.create(owner=request.user, content=content, date=date)
        newDiaryPage.save()
    return redirect('/')

@login_required
def index(request):
    today_pages = DiaryPage.objects.filter(owner=request.user).filter(date=date.today())
    return render(request, 'diaryapp/index.html', {'diarypages': today_pages})
