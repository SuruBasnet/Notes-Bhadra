from django.shortcuts import render
from .models import Note

# Create your views here.
def home(request):
    queryset = Note.objects.all()
    return render(request,'index.html',context={'notes':queryset})