from django.shortcuts import render, redirect
from .models import Note,NoteType,UserOtp
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
import random

# Create your views here.
@login_required(login_url='login')
def home_view(request):
    queryset = Note.objects.all()
    return render(request,'index.html',context={'notes':queryset})

@login_required(login_url='login')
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

@login_required(login_url='login')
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

@login_required(login_url='login')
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

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username,password=password)

        if user != None:
            login(request,user)
            return redirect('home')
        else:
            error_message = 'Invalid credentials!'
            return render(request,'login.html',context={'error':error_message})

    return render(request,'login.html')

def forgot_password_view(request):
    # Todo
    # User check according username (Ram)
    # Otp generate (random module) (22222)
    # Otp store according to user (Ram , 22222)
    # Email send otp o user's email
    if request.method == 'POST':
        error_message = ''
        username = request.POST.get('username')
        try:
            user = User.objects.get(username=username)
        except:
            error_message += 'User with this username doesnot exists!'

        if error_message != '':
            return render(request,'forgotpassword.html',context={'error':error_message})
        
        try:
            user_otp = UserOtp.objects.get(user=user)
            user_otp.delete()
        except:
            pass

        while True:
            otp = random.randrange(00000,99999)
            try:
                UserOtp.objects.get(otp=otp)
            except:
                break


        UserOtp.objects.create(otp=otp,user=user)
        send_mail('Forgot password otp', f'{otp} this is your otp for forgot password!',  'surubasnet824@gmail.com', [user.email])
        return redirect('password-change')
    return render(request,'forgotpassword.html')

def password_change_view(request):
    if request.method == 'POST':
        otp = request.POST.get('otp')
        password = request.POST.get('password')

        userotp = UserOtp.objects.get(otp=otp)

        user = userotp.user

        user.password = make_password(password)
        user.save()
        return redirect('login')
    return render(request,'passwordchange.html')