from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('atividades/', views.atividades, name='atividades'),
    path('materiais/', views.materiais, name='materiais'),
    path('equipe/', views.equipe, name='equipe'),
    path('certificados/', views.certificados, name='certificados'),
    path('login/', views.login_view, name='login'),
]

