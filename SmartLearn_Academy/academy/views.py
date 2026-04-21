from django.shortcuts import render

# Simple view functions - one for each page

def home(request):
    return render(request, 'home.html')

def courses(request):
    return render(request, 'courses.html')

def services(request):
    return render(request, 'services.html')

def gallery(request):
    return render(request, 'gallery.html')

def portfolio(request):
    return render(request, 'portfolio.html')

def social_media(request):
    return render(request, 'social_media.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    message = None
    form_data = None  # Store all submitted form data
    
    if request.method == 'POST':
        # Get all form fields
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject')
        message_text = request.POST.get('message')
        
        if name and email:
            # ===== PRINT TO TERMINAL (Console) =====
            # You'll see this in PowerShell when you submit the form
            print("\n" + "="*50)
            print("NEW CONTACT FORM SUBMISSION")
            print("="*50)
            print(f"Name: {name}")
            print(f"Email: {email}")
            print(f"Phone: {phone if phone else 'Not provided'}")
            print(f"Subject: {subject}")
            print(f"Message: {message_text}")
            print("="*50 + "\n")
            
            # Store form data to display on page
            form_data = {
                'name': name,
                'email': email,
                'phone': phone,
                'subject': subject,
                'message': message_text
            }
            
            message = f"Thank you {name}! We received your message."
    
    return render(request, 'contact.html', {
        'message': message,
        'form_data': form_data
    })

def career(request):
    return render(request, 'career.html')

def blog(request):
    return render(request, 'blog.html')
