from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import JobCardForm


def booking_form(request):
    if request.method == 'POST':
        form = JobCardForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Request successfully submitted. We will call for confirmation.',
            )
            return redirect('booking_form')
    else:
        form = JobCardForm()

    return render(request, 'bookings/booking_form.html', {'form': form})
