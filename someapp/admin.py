from django.contrib import admin
from .models import User, TransportType, PaymentMethod, Application, Review

admin.site.register(User)
admin.site.register(TransportType)
admin.site.register(PaymentMethod)
admin.site.register(Application)
admin.site.register(Review)