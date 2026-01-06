from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # main app URLs at home
    path('', include('main.urls')),

    # accounts app for login, register, dashboard
    path('accounts/', include('accounts.urls')),
    
    path('consultants/', include('consultants.urls')),
    
    path('ecommerce/', include('ecommerce.urls')),
]
