from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
import secrets
from .models import Advertisement, Response, Category, OneTimeCode
from .forms import RegistrationForm, VerificationForm, AdvertisementForm, ResponseForm
from django.contrib.auth import logout as auth_logout


def home(request):
    advertisements = Advertisement.objects.all().order_by('-created_at')
    categories = Category.objects.all()
    return render(request, 'board/home.html', {
        'advertisements': advertisements,
        'categories': categories
    })


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Пока просто логиним пользователя без верификации
            login(request, user)
            return redirect('home')
    else:
        form = RegistrationForm()
    return render(request, 'board/register.html', {'form': form})


@login_required
def create_advertisement(request):
    if request.method == 'POST':
        form = AdvertisementForm(request.POST)
        if form.is_valid():
            advertisement = form.save(commit=False)
            advertisement.author = request.user
            advertisement.save()
            return redirect('home')
    else:
        form = AdvertisementForm()
    return render(request, 'board/create_advertisement.html', {'form': form})


@login_required
def advertisement_detail(request, pk):
    advertisement = get_object_or_404(Advertisement, pk=pk)
    if request.method == 'POST':
        form = ResponseForm(request.POST)
        if form.is_valid():
            response = form.save(commit=False)
            response.advertisement = advertisement
            response.author = request.user
            response.save()
            return redirect('advertisement_detail', pk=pk)
    else:
        form = ResponseForm()
    return render(request, 'board/advertisement_detail.html', {
        'advertisement': advertisement,
        'form': form
    })


@login_required
def my_responses(request):
    my_advertisements = Advertisement.objects.filter(author=request.user)
    responses = Response.objects.filter(advertisement__in=my_advertisements)

    # Фильтрация по объявлению
    advertisement_filter = request.GET.get('advertisement')
    if advertisement_filter:
        responses = responses.filter(advertisement_id=advertisement_filter)

    return render(request, 'board/my_responses.html', {
        'responses': responses,
        'my_advertisements': my_advertisements
    })


@login_required
def accept_response(request, response_id):
    response = get_object_or_404(Response, pk=response_id)
    if response.advertisement.author == request.user:
        response.is_accepted = True
        response.save()
    return redirect('my_responses')


@login_required
def delete_response(request, response_id):
    response = get_object_or_404(Response, pk=response_id)
    if response.advertisement.author == request.user:
        response.delete()
    return redirect('my_responses')


def custom_logout(request):
    auth_logout(request)
    return redirect('home')