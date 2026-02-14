from django.urls import path
from.import views

urlpatterns = [
    path('',views.home_page,name='home'),
    path('create/',views.create_item,name='create'),
    path('edit/<int:id>',views.edit_item,name='edit'),
    path('delete/<int:id>',views.delete_item,name='delete'),
    path('confirmation/<int:id>',views.confirmation,name='confirmation'),

]
