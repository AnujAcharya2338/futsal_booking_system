from django.shortcuts import render, get_object_or_404, redirect
from ground.models import Ground
from .forms import BookingForm
def booking_page(request, ground_id):
    ground = get_object_or_404(Ground, id=ground_id)

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.ground = ground 
            booking.save()
            return redirect('bookings:booking_success')

    else:
        form = BookingForm()

    return render(request, 'bookings/booking.html', {'form': form, 'ground': ground})



def create_booking(request, ground_id):
    ground = get_object_or_404(Ground, id=ground_id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.ground = ground
            booking.save()
            return redirect('bookings:booking_success')

    else:
        form = BookingForm()
    return render(request, 'bookings/booking_form.html', {'form': form, 'ground': ground})

def booking_success(request):
    return render(request, 'bookings/success.html')

def grounds_list(request):
    grounds = [
        {'id': 1, 'name': 'Taudaha Futsal', 'location': 'Kathmandu'},
        {'id': 2, 'name': 'Field Futsal', 'location': 'Lalitpur'}
    ]
    return render(request, 'grounds/grounds_list.html', {'grounds': grounds})

