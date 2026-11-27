from django import forms
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from .models import Application, Review

User = get_user_model()

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}), label='Пароль', min_length=8)
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}), label='Повтор пароля')

    class Meta:
        model = User
        fields = ['username', 'full_name', 'birth_date', 'phone', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'birth_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

    def clean_username(self):
        username = self.cleaned_data['username']
        if not username.isalnum() or not username.isascii():
            raise ValidationError('Логин: только латиница и цифры')
        if len(username) < 6:
            raise ValidationError('Логин: минимум 6 символов')
        if User.objects.filter(username=username).exists():
            raise ValidationError('Такой логин уже занят')
        return username

    def clean(self):
        data = super().clean()
        if data.get('password') != data.get('password2'):
            raise ValidationError('Пароли не совпадают')
        return data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

class LoginForm(forms.Form):
    username = forms.CharField(label='Логин', widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={'class': 'form-control'}))

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['transport', 'start_date', 'payment']
        widgets = {
            'transport': forms.Select(attrs={'class': 'form-select'}),
            'start_date': forms.DateInput(format='%d.%m.%Y', attrs={'class': 'form-control', 'placeholder': 'ДД.ММ.ГГГГ'}),
            'payment': forms.Select(attrs={'class': 'form-select'}),
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['start_date'].input_formats = ['%d.%m.%Y']

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'text']
        widgets = {
            'rating': forms.Select(choices=[(i, str(i)) for i in range(1, 6)], attrs={'class': 'form-select'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }