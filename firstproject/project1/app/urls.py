from django.urls import path
from .import views

urlpatterns = [
    path('page1',views.page1, name='page1'),
    path('page2',views.page2, name='page2'),
    path('sum',views.sum, name='sum'),
    path('resultsum',views.resultsum, name='resultsum'),
    path('page3',views.page3, name='page3'),
    path('',views.navbar, name='navbar'),
    path('navext',views.navext, name='navext')
]
