
from django.urls import path
from .import views
urlpatterns = [
    path('',views.loginpage,name='loginpage'),
    path('signuppage',views.signuppage,name='signuppage'),
    path('adminhome',views.adminhome,name='adminhome'),
    path('course',views.course,name='course'),
    path('add_course',views.add_course,name='add_course'),
    path('student',views.student,name='student'),
    path('add_student',views.add_student,name='add_student'),
    path('show_std',views.show_std,name='show_std'),
    path('edit_student/<int:id>/', views.edit_student, name='edit_student'),
    path('delete/<int:id1>/', views.delete, name='delete'),
    path('user_sign',views.user_sign,name='user_sign'),
    path('log',views.log,name='log'),
    path('userhome',views.userhome,name='userhome'),
    path('profile',views.profile,name='profile'),
    path('edit_teacher/<int:id>/', views.edit_teacher, name='edit_teacher'),
    path('update_teacher/<int:id>/', views.update_teacher, name='update_teacher'),
    path('logoutfun',views.logoutfun,name='logoutfun'),
    path('show_teachers/', views.show_teachers, name='show_teachers'),
    path('delete_teacher/<int:id>/', views.delete_teacher, name='delete_teacher'),


]
