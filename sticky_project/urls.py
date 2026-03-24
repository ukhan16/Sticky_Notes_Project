from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from notes.views import register_view
from django.views.generic import RedirectView  #Khali raasta notes par bhejna hai.

urlpatterns = [
    path('admin/', admin.site.urls),
    path('notes/', include('notes.urls')),
    path('register/', register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/login/'), name='logout'),

    #Asal path se seedha notes khulega.
    path('', RedirectView.as_view(url='/notes/', permanent=True)), 
]