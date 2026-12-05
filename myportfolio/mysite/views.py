from django.shortcuts import render
from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from .models import ContactMessage
from .forms import ContactForm
# Create your views here.
def index(request):
  return render(request,'mysite/index.html')

def project(request):
  return render(request,'mysite/project.html')

def contact(request):
     if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            # Spam trap filled in = a bot. Pretend it worked, but save and send nothing.
            if data["website"]:
                messages.success(request, "Thanks! Your message has been sent.")
                return redirect("contact")

            # 1. Save it first, so it's never lost (read it at /admin)
            saved = ContactMessage.objects.create(
                name=data["name"],
                email=data["email"],
                subject=data["subject"],
                message=data["message"],
            )

            # 2. Then try to email it to your Gmail
            email = EmailMessage(
                subject=f"[Portfolio] {data['subject'] or 'New message'} - from {data['name']}",
                body=f"Name: {data['name']}\nEmail: {data['email']}\n\n{data['message']}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[settings.CONTACT_EMAIL],
                reply_to=[data["email"]],  # so you can just press Reply in Gmail
            )
            try:
                email.send()
                saved.emailed = True
                saved.save(update_fields=["emailed"])
            except OSError as error:
                # Gmail blocked (like on your PC right now): the message is still saved in admin
                print("Contact email failed (message is saved in admin):", repr(error))

            messages.success(request, "Thanks! Your message has been sent. I'll get back to you soon.")
            return redirect("contact")

        # Form has mistakes: show the page again with the red errors and what they typed
     else:
        form = ContactForm()

     return render(request, "mysite/contact.html", {"form": form})

def monochat(request):
  return render(request,'mysite/monochat.html')

def kks(request):
  return render(request,'mysite/kksproject.html')

def sitescraper(request):
  return render(request,'mysite/sitescraper.html')

def rolldice(request):
  return render(request,'mysite/rolldice.html')

def golady(request):
  return render(request,'mysite/golady.html')

def taskroute(request):
  return render(request,'mysite/taskroute.html')

# ---- Imports at the top of views.py (skip any you already have) ----
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.shortcuts import render

from .models import ContactMessage

from django.contrib.auth.decorators import login_required, user_passes_test

def owner_only(view):
    return login_required(
        user_passes_test(lambda u: u.is_superuser, login_url="portal_login")(view)
    )

# ---- Private inbox: only you (your admin login) can open it ----
@staff_member_required
def inbox(request):
    q = request.GET.get("q", "").strip()

    inbox_messages = ContactMessage.objects.all()  # newest first
    if q:
        inbox_messages = inbox_messages.filter(
            Q(name__icontains=q) | Q(email__icontains=q) | Q(subject__icontains=q) | Q(message__icontains=q)
        )

    return render(request, "mysite/inbox.html", {
        "inbox_messages": inbox_messages,
        "q": q,
        "total": ContactMessage.objects.count(),
        "not_emailed": ContactMessage.objects.filter(emailed=False).count(),
    })


