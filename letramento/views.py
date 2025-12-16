from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def atividades(request):
    return render(request, 'atividades.html')

def materiais(request):
    return render(request, 'materiais.html')

def equipe(request):
    return render(request, 'equipe.html')

def certificados(request):
    return render(request, 'certificados.html')

def login_view(request):
    return render(request, 'login.html')
