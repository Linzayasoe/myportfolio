from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',views.index,name='index'),
    path('projects/',views.project,name='projects'),
    path('contact/',views.contact,name='contact'),
    path('projects/monochat/',views.monochat,name="monochat"),
    path('projects/kksproject/',views.kks,name="kks"),
    path('projects/sitescraper/',views.sitescraper,name="sitescraper"),
    path('projects/rolldice/',views.rolldice,name="rolldice"),
    path('projects/goladygogo/',views.golady,name="golady"),
    path('projects/taskroute/',views.taskroute,name="taskroute"),
    path('inboxofme/', views.inbox, name='inbox'),

     path("portal/", auth_views.LoginView.as_view(
        template_name="mysite/login.html",
        redirect_authenticated_user=True,
    ), name="portal_login"),
    path("portal/logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("inbox/", views.inbox, name="inbox"),

]
