from django.urls import path
from app import views
urlpatterns = [
    path("",views.home,name="home"),
    path("about/",views.about,name="about"),
    path("project/",views.project,name="project"),
    path("contact/",views.contact_view,name="contact")
]
