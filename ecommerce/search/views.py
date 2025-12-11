from django.shortcuts import render
from django.views import View
from shop.models import Product

from django.db.models import Q
class SearchView(View):
    def get(self, request):
        query = request.GET['q']
        print(query)
        # ORM query to filter records from Table (two or more records)
        # Django Model Lookups
        # Q object
        p = Product.objects.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(
            price__icontains=query))  # case insensitives    #__icontains --> lookups
        print(p)
        context = {'products': p, 'query': query}
        return render(request, 'search.html',context)
