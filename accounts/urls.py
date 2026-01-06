from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('signup/', views.register_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    # path('consultant-dashboard/', views.consultant_dashboard, name='consultant_dashboard'),
   
    path('user-dashboard/', views.user_dashboard, name='user_dashboard'),
    
    path('admin/ajax/edit-user/', views.ajax_edit_user, name='ajax_edit_user'),
    path('admin/ajax/delete-user/', views.ajax_delete_user, name='ajax_delete_user'),
    path("ajax-add-user/", views.ajax_add_user, name="ajax_add_user"),


]
