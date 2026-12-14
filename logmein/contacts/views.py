#from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from .models import Contact
from .forms import ContactForm


@login_required
def contact_form(request):

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            contact = form.save(commit=False)

            # Associate contact with logged-in user
            contact.user = request.user

            contact.save()

            return redirect('contact_list')

    else:
        form = ContactForm()

    return render(
        request,
        'contacts/contact_form.html',
        {'form': form}
    )


@login_required
def contact_list(request):

    contacts = Contact.objects.filter(
        user=request.user
    )

    return render(
        request,
        'contacts/contact_list.html',
        {'contacts': contacts}
    )


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')