from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, AuthorForm, QuoteForm
from .models import Author, Quote

def home(request):
    quotes = Quote.objects.all()
    return render(request, 'quotes_app/home.html', {'quotes': quotes})

def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('home')
    return render(request, 'quotes_app/register.html', {'form': form})

@login_required
def add_author(request):
    form = AuthorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'quotes_app/add_author.html', {'form': form})

@login_required
def add_quote(request):
    form = QuoteForm(request.POST or None)
    if form.is_valid():
        quote = form.save(commit=False)
        quote.added_by = request.user
        quote.save()
        return redirect('home')
    return render(request, 'quotes_app/add_quote.html', {'form': form})

def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    quotes = Quote.objects.filter(author=author)
    return render(request, 'quotes_app/author_detail.html', {'author': author, 'quotes': quotes})
