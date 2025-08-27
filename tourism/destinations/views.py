from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import UpdateView, DeleteView, CreateView
from django.contrib.auth import views as auth_views
from rest_framework import viewsets

from .models import Destination, DestinationImage
from .serializers import DestinationSerializer, DestinationImageSerializer
from .forms import DestinationImageForm, RegisterForm, DestinationForm
from django.contrib.auth.models import User


# ✅ API Views
class DestinationViewSet(viewsets.ModelViewSet):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

class DestinationImageViewSet(viewsets.ModelViewSet):
    queryset = DestinationImage.objects.all()
    serializer_class = DestinationImageSerializer


# ✅ User Registration
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})


# ✅ Login View
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('destination_list')
        else:
            messages.error(request, 'Invalid username or password')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})


# ✅ Logout
def logout_view(request):
    logout(request)
    return redirect('login')


# ✅ List all destinations
def destination_list(request):
    destinations = Destination.objects.all()
    return render(request, 'index.html', {'destinations': destinations})


# ✅ Detail view
def destination_detail(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    return render(request, 'destination_detail.html', {'destination': destination})


# ✅ Create destination (only logged-in users)
def destination_create(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = DestinationForm(request.POST, request.FILES)
        if form.is_valid():
            destination = form.save(commit=False)
            destination.created_by = request.user
            destination.save()
            return redirect('destination_detail', pk=destination.pk)
    else:
        form = DestinationForm()
    return render(request, 'destination_form.html', {'form': form})




from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden


@login_required
def destination_update(request, pk):
    destination = get_object_or_404(Destination, pk=pk)

    # Only allow the creator to update
    if destination.created_by != request.user:
        return HttpResponseForbidden("❌ You are not allowed to edit this destination.")

    if request.method == 'POST':
        form = DestinationForm(request.POST, request.FILES, instance=destination)
        if form.is_valid():
            form.save()
            return redirect('destination_detail', pk=destination.id)
    else:
        form = DestinationForm(instance=destination)

    return render(request, 'destination_form.html', {'form': form})


@login_required
def destination_delete(request, pk):
    destination = get_object_or_404(Destination, pk=pk)

    # Check ownership
    if destination.created_by != request.user:
        return HttpResponseForbidden("❌ You are not allowed to delete this destination.")

    if request.method == 'POST':
        destination.delete()
        return redirect('destination_list')

    return render(request, 'destination_confirm_delete.html', {'destination': destination})


# ✅ Add image
def add_image(request):
    if request.method == 'POST':
        form = DestinationImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('destination_list')
    else:
        form = DestinationImageForm()
    return render(request, 'add_image.html', {'form': form})
