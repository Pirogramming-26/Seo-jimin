from django.urls import path
from . import views

app_name = "ideas"

urlpatterns = [
    path("", views.idea_list, name="idea_list"),                                    
    path("ideas/create/", views.idea_create, name="idea_create"),                
    path("ideas/<int:pk>/", views.idea_detail, name="idea_detail"),                   
    path("ideas/<int:pk>/update/", views.idea_update, name="idea_update"),         
    path("ideas/<int:pk>/delete/", views.idea_delete, name="idea_delete"),            
    path("ideas/<int:pk>/star/", views.toggle_star, name="toggle_star"),           
    path("ideas/<int:pk>/interest/", views.adjust_interest, name="adjust_interest"),  
    path("devtool/", views.devtool_list, name="devtool_list"),                   
    path("devtool/create/", views.devtool_create, name="devtool_create"),         
    path("devtool/<int:pk>/", views.devtool_detail, name="devtool_detail"),          
    path("devtool/<int:pk>/update/", views.devtool_update, name="devtool_update"),    
    path("devtool/<int:pk>/delete/", views.devtool_delete, name="devtool_delete"), 
]