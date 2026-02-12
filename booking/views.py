# from django.shortcuts import render

# # Create your views here.
# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Welcome to Pickup Booking App 🚚")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

# from pickup_project import booking
from .models import Booking
from .forms import BookingForm

@login_required
def booking_list(request):
    # bookings = Booking.objects.all()
    bookings = Booking.objects.filter(user=request.user)
    return render(request, "booking/booking_list.html", {
        "bookings": bookings
    })

@login_required
def booking_create(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            return redirect("booking_list")
    else:
        form = BookingForm()

    return render(request, "booking/booking_form.html", {"form": form})

@login_required
def booking_update(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    form = BookingForm(request.POST or None, instance=booking)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("booking_list")

    return render(request, "booking/booking_form.html", {"form": form})

@login_required
def booking_delete(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if request.method == "POST":
        booking.delete()
        return redirect("booking_list")

    return render(request, "booking/booking_confirm_delete.html", {"booking": booking})