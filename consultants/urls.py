 
from django.urls import path
from accounts import views as accounts_views

urlpatterns = [

  path('consultant-dashboard/', accounts_views.consultant_dashboard, name='consultant_dashboard'),
]
