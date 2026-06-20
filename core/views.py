from django.shortcuts import render
from django.core.paginator import Paginator
from .forms import AppReviewForm, BookReviewForm, PersonSearchForm
from .models import Person

def app_review_view(request):
    form = AppReviewForm(request.POST or None)
    data = None
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
    return render(request, 'app_review.html', {'form': form, 'data': data})

def book_review_view(request):
    form = BookReviewForm(request.POST or None)
    data = None
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
    return render(request, 'book_review.html', {'form': form, 'data': data})

def person_search_view(request):
    form = PersonSearchForm(request.GET or None)
    results = Person.objects.all()

    if form.is_valid():
        if form.cleaned_data.get('full_name'):
            results = results.filter(full_name__icontains=form.cleaned_data['full_name'])
        if form.cleaned_data.get('city'):
            results = results.filter(city__icontains=form.cleaned_data['city'])

    paginator = Paginator(results, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'person_search.html', {'form': form, 'page_obj': page_obj})