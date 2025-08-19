from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Glace Ice cream Admin"
admin.site.site_title = "Glace Ice cream Admin"
admin.site.index_title = "Welcome to Glace Ice cream"
from myapp import views

urlpatterns = [
    path("", views.index, name= 'home'),
    path("about", views.about, name= 'about'),
    path("service", views.service, name= 'service'),
    path("contact/", views.contact, name= 'contact')
]
