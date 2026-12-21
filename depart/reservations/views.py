from django.http import HttpResponse
from django.shortcuts import render

def etat(request):
    return HttpResponse("OK", content_type="text/plain")
