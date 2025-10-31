from django.shortcuts import render, redirect, get_object_or_404
from .models import Ground
from .forms import GroundForm

def ground_list(request):
    grounds = Ground.objects.all()
    # ground/views.py
    return render(request, 'ground/ground.html', {'grounds': grounds})


def add_ground(request):
    if request.method == 'POST':
        form = GroundForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('ground_list')
    else:
        form = GroundForm()
    return render(request, 'add_ground.html', {'form': form})

def edit_ground(request, pk):
    ground = get_object_or_404(Ground, pk=pk)
    if request.method == 'POST':
        form = GroundForm(request.POST, request.FILES, instance=ground)
        if form.is_valid():
            form.save()
            return redirect('ground_list')
    else:
        form = GroundForm(instance=ground)
    return render(request, 'edit_ground.html', {'form': form})

def delete_ground(request, pk):
    ground = get_object_or_404(Ground, pk=pk)
    if request.method == 'POST':
        ground.delete()
        return redirect('ground_list')
    return render(request, 'delete_ground.html', {'ground': ground})

def ground_list(request):
    grounds = Ground.objects.all()
    return render(request, 'ground/ground_list.html', {'grounds': grounds})

def ground_detail(request, ground_id):
    # For booking a specific ground
    ground = {'id': ground_id, 'name': f'Ground {ground_id}'}  # replace with DB query if available
    return render(request, 'bookings/booking.html', {'ground': ground})