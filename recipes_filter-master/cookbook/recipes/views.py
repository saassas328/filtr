from re import search

from django.shortcuts import render
from .models import Recipe, Category


def index(request):
    recipes = Recipe.objects.select_related('category').all()
    categories = Category.objects.all()

    #поиск по наименованию
    search_name = request.GET.get('search', '')
    if search_name:
        recipes = recipes.filter(name__icontains=search_name)

    #фильтрация по категории
    filter_category  = request.GET.get('filter_category', '')
    if filter_category:
        recipes = recipes.filter(category=filter_category)


    contex = {
        'recipes': recipes,
        'search_name': search_name,
        'filter_category': filter_category,
        'categories': categories

    }

    return render(request, 'index.html', contex)




