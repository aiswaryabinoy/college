from django.urls import path
from . import views

urlpatterns = [
    path('', views.products, name='products'),
    path('add_details', views.add_details, name='add_details'),
    path('show_details', views.show_details, name='show_details'),
    path('delete/<int:pk>',views.delete,name='delete'),
    path('edit/<int:pk>',views.edit,name='edit'),
    path('edit_details/<int:pk>',views.edit_details,name='edit_details'),
    path('card/<int:p>', views.card, name='card'),

]