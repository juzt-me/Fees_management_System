from django.contrib import admin
from django.urls import path
from fees_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('home/', views.home, name='home'),
    path('logout/', views.logout_view, name='logout'),
    path('pay/', views.fees_payment, name='pay_fee'),
]
