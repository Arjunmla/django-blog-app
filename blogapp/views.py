from django.shortcuts import render,redirect,get_object_or_404
from .models import Blog,Profile
from .forms import Blogform,ProfileForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required



# Create your views here.
def home(request):
    blogs=Blog.objects.all().order_by('-created_at')[:3]
    return render(request,'home.html',{'blogs':blogs})

def blogs(request):
    blogs=Blog.objects.all().order_by('created_at')
    return render(request,'blogs.html',{'blogs':blogs})

@login_required(login_url='login')
def create_blog(request):
    if request.method=="POST":
        form=Blogform(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('blogs')

    else:
        form=Blogform()
    return render(request,'create_blog.html',{'form':form})

def blog_detail(request,id):
    blog=get_object_or_404(Blog,id=id)
    return render(request,'blog_detail.html',{'blog':blog})

@login_required(login_url='login')
def update_blog(request, id):
    blog = get_object_or_404(Blog, id=id)

    if request.method == "POST":
        form = Blogform(request.POST, request.FILES, instance=blog)

        if form.is_valid():
            form.save()
            return redirect('blog_detail', id=blog.id)

    else:
        form = Blogform(instance=blog)
    return render(request, 'update_blog.html', {'form': form,'blog':blog})

@login_required(login_url='login')
def delete_blog(request,id):
    blog=get_object_or_404(Blog,id=id)
    if request.method=="POST":
            blog.delete()
            return redirect('blogs')
    return render(request,'delete_blog.html',{'blog':blog})


@login_required(login_url='login')
def dashboard(request):
    return render(request,'dashboard.html')



def about(request):
    return render(request,'about.html')


def contact(request):
    return render(request,'contact.html')

def register(request):
    if request.method=="POST":
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')

        if password!=confirm_password:
            messages.error(request,"Password Does Not Match.")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request,"Username already Exists.")
            return redirect('register')
        if User.objects.filter(email=email).exists():
            messages.error(request,"Email already Exists.")
            return redirect('register')



        User.objects.create_user(username=username,email=email,password=password)
        messages.success(request,"Registration Successfull!.Please Login ")
        return redirect('login')

    return render(request,'register.html')

def login_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            messages.success(request,"Login Successfull")
            next_url = request.POST.get('next') or request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect("home")
        else:
            messages.error(request,"Invalid Username Or Password")
            return redirect('login')
    return render(request,'login.html')

def logout_view(request):
    logout(request)
    messages.success(request,"You Have Been Logged Out")
    return redirect("login")


@login_required
def profile(request):
    obj, created = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect('profile')
    return render(request, 'profile_pic.html', {'form': form})
