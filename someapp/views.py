from django.http import HttpResponse

def someview(request):
    return HttpResponse("Работает!")