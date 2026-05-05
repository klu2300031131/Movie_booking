from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('signin/', views.signin, name='signin'),
    path('movies/', views.movie_list, name='movie_list'),
    path('movie-details/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('seat-selection/', views.seat_selection, name='seat_selection'),
    path('payment/', views.payment_view, name='payment'),
    path('send-ticket-email/', views.send_ticket_email, name='send_ticket_email'),


]
