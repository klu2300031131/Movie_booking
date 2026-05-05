from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from .models import Movie

def home(request):
    movies = Movie.objects.all()
    return render(request, 'home.html', {'movies': movies})

def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'movie_list.html', {'movies': movies})

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, 'movie_detail.html', {'movie': movie})

def login_view(request):
    context = {'error': None}
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            context['error'] = "Invalid credentials"
    return render(request, 'login.html', context)

def signin(request):
    return render(request, 'signin.html')

@login_required
def seat_selection(request):
    movie_id = request.GET.get('movie_id')
    movie = get_object_or_404(Movie, id=movie_id)

    context = {
        'movie': movie,
        'location': request.GET.get('location'),
        'theater': request.GET.get('theater'),
        'date': request.GET.get('date'),
        'showtime': request.GET.get('showtime'),
        'persons': request.GET.get('persons'),
    }
    return render(request, 'seat_selection.html', context)

@login_required
def payment_view(request):
    movie_id = request.GET.get('movie_id')
    seats = request.GET.get('seats')
    price = request.GET.get('price')
    location = request.GET.get('location')
    showtime = request.GET.get('showtime')

    movie = get_object_or_404(Movie, id=movie_id)

    context = {
        'movie': movie,
        'seats': seats,
        'price': price,
        'location': location,
        'showtime': showtime,
    }
    return render(request, 'payment.html', context)

def send_ticket_email(request):
    if request.method == "POST":
        email = request.POST.get("email")
        movie = request.POST.get("movie")
        theater = request.POST.get("theater")
        location = request.POST.get("location")
        date = request.POST.get("date")
        showtime = request.POST.get("showtime")
        seats = request.POST.get("seats")
        price = request.POST.get("price")

        subject = f"🎟️ Your BoxOfficeX Ticket for {movie}"
        message = f"""
Hello,

Thank you for booking with BoxOfficeX! Here are your ticket details:

🎬 Movie: {movie}
📍 Theater: {theater}
📌 Location: {location}
📅 Date: {date}
⏰ Showtime: {showtime}
💺 Seats: {seats}
💵 Total Price: ₹{price}

Please show the QR code on the payment page at the theater.

Enjoy the movie!
- BoxOfficeX
"""
        try:
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email], fail_silently=False)
            context = {
                'message': '✅ Ticket sent to your email successfully!',
                'movie': get_object_or_404(Movie, title=movie),
                'theater': theater,
                'location': location,
                'date': date,
                'showtime': showtime,
                'seats': seats,
                'price': price
            }
        except Exception as e:
            context = {
                'error': f"❌ Failed to send email: {str(e)}",
                'movie': get_object_or_404(Movie, title=movie),
                'theater': theater,
                'location': location,
                'date': date,
                'showtime': showtime,
                'seats': seats,
                'price': price
            }
        return render(request, 'payment.html', context)
