
from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student

def home(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    students = Student.objects.all()
    return render(request, 'idcards/home.html', {'form': form, 'students': students})
