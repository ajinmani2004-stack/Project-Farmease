from django.shortcuts import render


def ecommerce_view(request):
    return render(request, 'ecommerce/pages/ecommerce.html')

