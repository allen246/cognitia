from django.shortcuts import render, get_object_or_404
from django.core.mail import send_mail
from django.conf import settings

from .models import Service, ProgramPillar, HomeSection, ContactMessage

def home(request):
    sections = HomeSection.objects.filter(is_active=True).order_by("order")
    services_qs = Service.objects.filter(is_active=True).order_by("order")
    pillars_qs = ProgramPillar.objects.filter(is_active=True).order_by("order")
    context = {
        "sections": sections,
        "highlight_services": services_qs,
        "highlight_pillars": pillars_qs,
    }
    return render(request, "core/home.html", context)

def about(request):
    return render(request, "core/about.html")

def services(request):
    services_qs = Service.objects.filter(is_active=True).order_by("order")
    return render(request, "core/services.html", {"services": services_qs})

def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug, is_active=True)
    return render(request, "core/service_detail.html", {"service": service})

def pillars(request):
    pillars_qs = ProgramPillar.objects.filter(is_active=True).order_by("order")
    return render(request, "core/pillars.html", {"pillars": pillars_qs})

def pillar_detail(request, slug):
    pillar = get_object_or_404(ProgramPillar, slug=slug, is_active=True)
    return render(request, "core/pillar_detail.html", {"pillar": pillar})

def impact(request):
    return render(request, "core/impact.html")

def terms(request):
    return render(request, "core/terms.html")

def contact(request):
    context = {}
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                message=message,
            )
            full_message = f"From: {name} <{email}>\n\n{message}"
            try:
                send_mail(
                    subject="New enquiry from Cognitia website",
                    message=full_message,
                    from_email=getattr(settings, "DEFAULT_FROM_EMAIL", None),
                    recipient_list=[getattr(settings, "CONTACT_EMAIL", "you@example.com")],
                    fail_silently=False,
                )
                context["success"] = True
            except Exception:
                context["success"] = False
                context["error"] = "There was a problem sending your message. Please try again later."
        else:
            context["error"] = "Please fill in all fields."

        context["name"] = name
        context["email"] = email
        context["message"] = message

    return render(request, "core/contact.html", context)
