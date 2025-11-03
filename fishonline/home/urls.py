from django.urls import path 
from . import views
urlpatterns = [

    path('',views.index,name="index"),
    path('loginn/',views.loginn,name="loginn"),
    path('login_action/',views.login_action,name="login_action"),
    path('register/',views.register,name="register"),
    path('about/',views.about,name="about"),
    path('distributor_action/',views.distributor_action,name="distributor_action"),
    path('addfish/',views.addfish,name="addfish"),
    path('fishlist/', views.fishlist, name="fishlist"),
    path('addfood/', views.addfood, name="addfood"),
    path('foodlist/', views.foodlist, name="foodlist"),
    path('listdistributor/', views.listdistributor, name="listdistributor"),
    path('images/',views.images,name="images"),
    path('user_action/',views.user_action,name="user_action"),
    path('admin_home/',views.admin_home,name="admin_home"),
    path('listfish/',views.listfish,name="listfish"), 
    path('fishbook/',views.fishbook,name="fishbook"), 
    path('foodbook/',views.foodbook,name="foodbook"), 

    path('feedback/',views.feedback,name="feedback"), 
    path('reply_feedback/',views.reply_feedback,name="reply_feedback"), 
    path('history/',views.history,name="history"),

    path('user_home/',views.user_home,name="user_home"),
    path('logout_view/',views.logout_view,name="logout_view"),
    path('distributor_home/',views.distributor_home,name="distributor_home"),
    path('addfish/',views.addfish,name="addfish"),
    path('delete/', views.delete, name='delete'),
    path('fooddelete/', views.fooddelete, name='fooddelete'),
    path('foodlist/', views.foodlist, name='foodlist'),
    path('foodlist_user/', views.foodlist_user, name='foodlist_user'),
    path('dis_delete/', views.dis_delete, name='dis_delete'),
    path('bookings/', views.bookings, name='bookings'),
    path('work_list/', views.work_list, name='work_list'),
    path('status/', views.status, name='status'),
    path('assign_distributor/', views.assign_distributor, name='assign_distributor'),
    path('listdistributor/', views.listdistributor, name='listdisributor'),
    

]







