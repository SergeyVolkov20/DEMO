from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Application
from .forms import RegisterForm, LoginForm, ApplicationForm, ReviewForm

User = get_user_model()

def register_view(request):
    if request.user.is_authenticated: return redirect('profile')
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Регистрация успешна! Войдите.')
        return redirect('login')
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated: return redirect('profile')
    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = authenticate(request, username=form.cleaned_data['username'], password=form.cleaned_data['password'])
        if user:
            login(request, user)
            return redirect('profile')
        messages.error(request, 'Неверный логин или пароль')
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def profile_view(request):
    apps = request.user.application_set.all()
    return render(request, 'profile.html', {'applications': apps})

@login_required
def application_create(request):
    form = ApplicationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        app = form.save(commit=False)
        app.user = request.user
        app.save()
        messages.success(request, 'Заявка отправлена!')
        return redirect('profile')
    return render(request, 'application_create.html', {'form': form})

@login_required
def add_review(request, app_id):
    application = get_object_or_404(Application, pk=app_id, user=request.user)
    if application.status != 'done' or hasattr(application, 'review'):
        return redirect('profile')
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.application = application
            review.save()
    return redirect('profile')

def admin_login_view(request):
    if request.method == 'POST':
        if request.POST.get('username') == 'Admin26' and request.POST.get('password') == 'Demo20':
            request.session['is_admin'] = True
            return redirect('admin_panel')
        messages.error(request, 'Неверные данные')
    return render(request, 'admin_login.html')

def admin_panel(request):
    if not request.session.get('is_admin'): return redirect('admin_login')
    
    status_filter = request.GET.get('status', '')
    qs = Application.objects.all().order_by('-created_at')
    if status_filter: qs = qs.filter(status=status_filter)

    if request.method == 'POST':
        app_id = request.POST.get('app_id')
        new_status = request.POST.get('status')
        app = get_object_or_404(Application, pk=app_id)
        app.status = new_status
        app.save()
        messages.success(request, f'Статус заявки №{app.id} обновлен')
        return redirect('admin_panel')

    paginator = Paginator(qs, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    
    return render(request, 'admin_panel.html', {'page_obj': page_obj, 'status_filter': status_filter, 'statuses': Application.STATUS})