from django.shortcuts import redirect, render

from .forms import JobCardForm


def booking_form(request):
    if request.method == 'POST':
        form = JobCardForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('booking_submitted')
    else:
        form = JobCardForm()

    return render(request, 'bookings/booking_form.html', {'form': form})


def booking_submitted(request):
    return render(request, 'bookings/booking_submitted.html')
