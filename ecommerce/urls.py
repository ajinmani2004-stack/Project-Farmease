from django.urls import path
from . import views

urlpatterns = [
path('ecommerce-page/', views.ecommerce_view, name='ecommerce_page'),

]
