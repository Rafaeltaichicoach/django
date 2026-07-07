from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Panel de administración
    path('admin/', admin.site.urls),

    # Autenticación nativa de Django (login / logout)
    path('accounts/login/', auth_views.LoginView.as_view(template_name='web/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='lista_productos'), name='logout'),

    # App web en la raíz
    path('', include('web.urls')),
]
