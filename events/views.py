from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Event, Registration
from .forms import CustomUserCreationForm, EventForm

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful.")
            return redirect('home')
        messages.error(request, "Unsuccessful registration. Invalid information.")
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

def home(request):
    if request.user.is_authenticated:
        if request.user.is_organizer:
            events = Event.objects.filter(organizer=request.user)
            return render(request, 'events/organizer_dashboard.html', {'events': events})
        elif request.user.is_participant:
            available_events = Event.objects.exclude(registrations__participant=request.user)
            registered_events = Registration.objects.filter(participant=request.user)
            return render(request, 'events/participant_dashboard.html', {
                'available_events': available_events,
                'registered_events': registered_events
            })
    return render(request, 'home.html')

@login_required
def event_create(request):
    if not request.user.is_organizer:
        messages.error(request, "Only organizers can create events.")
        return redirect('home')
        
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            messages.success(request, "Event created successfully!")
            return redirect('home')
    else:
        form = EventForm()
    return render(request, 'events/event_form.html', {'form': form, 'action': 'Create'})

@login_required
def event_update(request, pk):
    event = get_object_or_404(Event, pk=pk, organizer=request.user)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, "Event updated successfully!")
            return redirect('home')
    else:
        form = EventForm(instance=event)
    return render(request, 'events/event_form.html', {'form': form, 'action': 'Update'})

@login_required
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk, organizer=request.user)
    if request.method == 'POST':
        event.delete()
        messages.success(request, "Event deleted successfully!")
        return redirect('home')
    return render(request, 'events/event_confirm_delete.html', {'event': event})

@login_required
def event_participants(request, pk):
    event = get_object_or_404(Event, pk=pk, organizer=request.user)
    registrations = Registration.objects.filter(event=event)
    return render(request, 'events/event_participants.html', {'event': event, 'registrations': registrations})

@login_required
def register_for_event(request, pk):
    if not request.user.is_participant:
        messages.error(request, "Only participants can register for events.")
        return redirect('home')
        
    event = get_object_or_404(Event, pk=pk)
    Registration.objects.get_or_create(participant=request.user, event=event)
    messages.success(request, f"Successfully registered for {event.title}!")
    return redirect('home')

@login_required
def cancel_registration(request, pk):
    event = get_object_or_404(Event, pk=pk)
    registration = Registration.objects.filter(participant=request.user, event=event).first()
    if registration:
        registration.delete()
        messages.success(request, f"Registration for {event.title} cancelled.")
    return redirect('home')
