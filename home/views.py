from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.urls import reverse, reverse_lazy
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView


class SignUpView(CreateView):
    model = User
    form_class = UserCreationForm
    template_name = 'home/signup.html'
    success_url = reverse_lazy('login')

class HomeView(TemplateView):
    template_name= 'home/welcome.html'
    extra_context={"today": datetime.today()}

class AuthorizedView(LoginRequiredMixin,TemplateView):
    template_name= 'home/authorized.html'
    login_url= '/admin'

class LoginInterfaceView(LoginView):
    template_name = 'home/login.html'

def logout_view(request):
    logout(request)
    rendered_template = render(request, 'home/logout.html')
    return rendered_template