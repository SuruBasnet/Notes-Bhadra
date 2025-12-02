from django.shortcuts import render, redirect
from .models import Note,NoteType
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

# Create your views here.
def home_view(request):
    queryset = Note.objects.all()
    return render(request,'index.html',context={'notes':queryset})

def create_note_view(request):
    queryset = NoteType.objects.all()
    if request.method == 'POST':
        error_message = ''
        title = request.POST.get('title')
        description = request.POST.get('description')
        type = request.POST.get('type')

        if title == '':
            error_message += 'Title is required!'

        if description == '':
            error_message += 'Description is required!'

        if type == '':
            error_message += 'Type is required!'

        if error_message != '':
            return render(request,'create_note.html',context={'note_types':queryset,'error':error_message})

        note_type_queryset = NoteType.objects.get(id=type)
        Note.objects.create(title=title,description=description,note_type=note_type_queryset)
    return render(request,'create_note.html',context={'note_types':queryset})

def edit_note_view(request,pk):
    note_queryset = Note.objects.get(id=pk)
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        type = request.POST.get('type')

        note_type_queryset = NoteType.objects.get(id=type)

        note_queryset.title = title
        note_queryset.description = description
        note_queryset.type = note_type_queryset

        note_queryset.save()

    queryeset = NoteType.objects.all()
    return render(request,'edit_note.html',context={'note_types':queryeset, 'note':note_queryset})

def delete_note_view(request,pk):
    note_queryset = Note.objects.get(id=pk)
    note_queryset.delete()
    return redirect('home')

def register_view(request):
    if request.method == 'POST':
        error_message = ''
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        hash_password = make_password(password)

        try:
            User.objects.get(username=username)
            error_message += 'Username must be unique. This username already exists!'
        except:
            pass
        
        if error_message != '':
            return render(request,'register.html',context={'error':error_message})
        else: 
            User.objects.create(username=username,email=email,password=hash_password)

    return render(request,'register.html')