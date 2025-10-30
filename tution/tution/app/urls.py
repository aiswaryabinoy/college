from django.urls import path
from .import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('teacher_signup', views.teacher_signup, name='teacher_signup'),
    path('student_signup', views.student_signup, name='student_signup'),
    path('student_register_fun', views.student_register_fun, name='student_register_fun'),
    path('teacher_register_fun', views.teacher_register_fun, name='teacher_register_fun'),
    path('adminhome',views.adminhome,name='adminhome'),
    path('teacherhome',views.teacherhome,name='teacherhome'),
    path('studenthome',views.studenthome,name='studenthome'),
    path('loginpage',views.loginpage,name='loginpage'),
    path('login_fun',views.login_fun,name='login_fun'),
    path('aprovalpage',views.aprovalpage,name='aprovalpage'),
    path('aprove/<int:k>',views.aprove,name='aprove'),
    path('disaprove/<int:k>',views.disaprove,name='disaprove'),
    path('resetpass',views.resetpass, name='resetpass'),
    path('reset_password_fun',views.reset_password_fun,name='reset_password_fun')
      
]
