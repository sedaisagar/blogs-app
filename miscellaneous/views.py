from django.shortcuts import render, redirect

from miscellaneous.forms import ContactForm
from miscellaneous.models import Contact

# Create your views here.
def contact_page(request):
    # if request.method == "POST":
    #     name = request.POST.get('name')
    #     email = request.POST.get('email')   
    #     message = request.POST.get('message')
    #     print(name, email, message)
    #     # No return
    #     contact = Contact.objects.create(
    #         name=name, 
    #         email=email, 
    #         message=message
    #     )
    #     print("INSERTED CONTACT: ", contact)

    #     return redirect('contact')

    if request.method == "POST":
        form = ContactForm(data=request.POST)

        if form.is_valid():
            form.save()
            return redirect('contact')
        else:
            context = {
                "form": form,
            }
            return render(request, 'contact.html', context)

    else:
        # GET request
        context = {
            "form":ContactForm(),
        }
        return render(request, 'contact.html', context)