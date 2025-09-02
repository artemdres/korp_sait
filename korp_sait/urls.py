"""
URL configuration for korp_sait project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from korp_sait.obrabocik import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path("",glavnai, name="glavnai"),
    path("events", events),
    path("forma_event", forma_event, name="forma_event"),
    path("save_event", save_event ),
    path("event/<int:event_id>/", event),
    path("accounts/login/", accounts_login, name="vxod"),
    path("proverka_login", proverka_login),
    path("exet", exet),
    path("registr", registr),
    path("proverka_reg", proverka_reg )
    
]
