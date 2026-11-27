from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator


class User(AbstractUser):
    full_name = models.CharField('ФИО', max_length=150, blank=True, null=True)
    birth_date = models.DateField('Дата рождения', blank=True, null=True)
    phone = models.CharField('Телефон', max_length=20, blank=True, null=True)
    email = models.EmailField('E-mail', unique=True)
    username = models.CharField('Логин', max_length=50, unique=True,
        validators=[RegexValidator(r'^[A-Za-z0-9]{6,}$')])


class TransportType(models.Model):
    name = models.CharField('Название', max_length=100, unique=True)

    def __str__(self):
        return self.name


class PaymentMethod(models.Model):
    name = models.CharField('Название', max_length=100, unique=True)

    def __str__(self):
        return self.name


class Application(models.Model):
    STATUS = [('new','Новая'),('active','Идет обучение'),('done','Обучение завершено')]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    transport = models.ForeignKey(TransportType, on_delete=models.PROTECT)
    payment = models.ForeignKey(PaymentMethod, on_delete=models.PROTECT)
    start_date = models.DateField('Дата начала')
    status = models.CharField(max_length=10, choices=STATUS, default='new')
    created_at = models.DateTimeField(auto_now_add=True)


class Review(models.Model):
    application = models.OneToOneField(Application, on_delete=models.CASCADE)
    text = models.TextField()
    rating = models.PositiveSmallIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)