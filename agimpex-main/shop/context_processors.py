from django.db import models

from .favourites import Favorites
from .models import Category, Product
from django.db.models import F
from django.db.models import Case, When, Value, BooleanField

def product_list(request):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    return {
        'category': category,
        'categories': categories,
        'products': products,
        'construction_goods': Product.objects.filter(
            category__slug='construction-products',
            available=True
        ).order_by('created')[:5],

        # 'all_construction_goods': Product.objects.filter(
        #     category__slug='construction-products',
        #     available=True
        # ).order_by('created')[:8],



        'all_construction_goods': Product.objects.filter(
            category__slug='construction-products',
            available=True
        ).annotate(
            has_discount=Case(
                When(old_price__gt=models.F('price'), then=Value(True)),
                default=Value(False),
                output_field=BooleanField()
            )
        ).order_by('-has_discount', '-created'),

            'total_construction_goods': Product.objects.filter(
                category__slug='construction-products',
                available=True
            ).order_by('created'),

            'natural_stones': Product.objects.filter(
                category__slug='natural-stones',
                available=True
            ).order_by('created')[:5],

        'all_natural_stones': Product.objects.filter(
            category__slug='natural-stones',
            available=True
        ).order_by('created'),

       'discounted_products': Product.objects.filter(
        available=True,
        old_price__isnull=False,
        old_price__gt=F('price')
        ).order_by('created')[:5],

        'top_products': Product.objects.filter(
            available=True,
            old_price__isnull=False,
            old_price__gt=F('price')
        ).order_by('created')[:5],

    }


def favorite_products(request):
    favorites = Favorites(request)
    return {
        'favorite_product_ids': favorites.get_ids()
    }