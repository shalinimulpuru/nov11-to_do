
from django.urls import  path
from . import views

urlpatterns = [
    
    path('', views.home_page),
    path('get_user/<int:input_id>',views.get_user),
    path('create_users/',views.create_users),
    path('get_user1/',views.get_user1),
    path('updated_user/<int:input_id>',views.updated_user)

]