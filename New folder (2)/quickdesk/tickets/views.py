from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Ticket, User
from .forms import RegisterForm, TicketForm

def index(request):
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful! You can now login.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('index')

@login_required
def dashboard(request):
    user = request.user
    tickets = Ticket.objects.all()
    if user.role == 'agent':
        tickets = Ticket.objects.filter(assigned_to=user)
    elif user.role == 'end_user':
        tickets = Ticket.objects.filter(user=user)
    return render(request, 'dashboard.html', {'tickets': tickets})

@login_required
def create_ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.user = request.user
            ticket.save()
            messages.success(request, 'Ticket created successfully.')
            return redirect('dashboard')
    else:
        form = TicketForm()
    return render(request, 'create_ticket.html', {'form': form})

@login_required
def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    agents = User.objects.filter(role='agent')
    if request.method == 'POST' and request.user.role in ['admin', 'agent']:
        ticket.status = request.POST['status']
        assigned_id = request.POST.get('assigned_to')
        if assigned_id:
            ticket.assigned_to_id = assigned_id
        ticket.save()
        messages.success(request, 'Ticket updated successfully.')
        return redirect('ticket_detail', pk=pk)
    return render(request, 'ticket_detail.html', {'ticket': ticket, 'agents': agents})
