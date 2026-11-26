from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import InquiryForm
from .models import FAQ, Service, SiteSettings

def home(request):
    site = SiteSettings.objects.first() or SiteSettings()
    form = InquiryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        if not site.privacy:
            form.add_error(None, 'El formulario estará disponible cuando se complete la información de privacidad.')
        else:
            form.save()
            messages.success(request, 'Solicitud recibida. Gracias por contarme tus objetivos.')
            return redirect('/#contacto')
    return render(request, 'website/home.html', {'site': site, 'services': Service.objects.filter(active=True), 'faqs': FAQ.objects.all(), 'form': form})
