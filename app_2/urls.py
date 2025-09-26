from tkinter.font import names

from django.urls import path
from . import views
urlpatterns=[path('',views.home,name='home'),
             path("login/", views.user_login, name="login"),
             path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
             path("staff-dashboard/", views.staff_dashboard, name="staff_dashboard"),
             path("student-dashboard/", views.student_dashboard, name="student_dashboard"),
             path('edit_profile/',views.edit_profile,name='edit_profile'),
             path('logout/', views.user_logout, name='logout'),
             path('email/',views.subscribe,name='email'),
             path('set_cookie/',views.set_cookie,name='set_cookie'),
             path('get_cookie/',views.get_cookie,name='get_cookie'),
             path('delete_cookie/',views.delete_cookie,name='delete_cookie'),
             path("sess_login/", views.sess_login, name="sess_login"),
             path("dashboard/", views.user_dashboard, name="dashboard"),
             path('register/',views.register,name='register')
             ]