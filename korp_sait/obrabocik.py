
from django.http import HttpResponse
from django.shortcuts import render, redirect
from korp_sait import models
from korp_sait import form
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from korp_sait import form





@login_required
def glavnai(zapros):
    otvet=render(zapros, "glavnai.html")
    return otvet







def events(zapros):
    zapisi=models.Event.objects.all()
    
    otvet=render(zapros, "events.html", {"sobitia":zapisi})
    return otvet






def forma_event(zapros):
    obekt_sozdaie_form=form.forma_eventa()
    otvet=render(zapros, "forma_event.html", {"sozdanie_form": obekt_sozdaie_form} )
    return otvet


def save_event(zapros):
    obekt_zapolnen=form.forma_eventa(zapros.POST)
    if obekt_zapolnen.is_valid()==True:
        obekt_zapolnen.save()
        otvet=redirect("forma_event")
        return otvet
    else:
        otvet=render(zapros, "forma_event.html", {"sozdanie_form": obekt_zapolnen} )
        return otvet
    

def event(zapros, event_id):
    try:
        event=models.Event.objects.get(id=event_id)
        otvet=render(zapros,"event.html", {"event":event})
        return otvet
    except models.Event.DoesNotExist:
        otvet=render(zapros, "osibka.html")
        return otvet
    

def accounts_login(zapros):
    otvet=render(zapros, "accounts_login.html")
    return otvet


def proverka_login(zapros):
    log=zapros.POST["login"]
    pas=zapros.POST["password"]
    pol=authenticate(zapros, username=log, password=pas)
    if pol==None:
        otvet=render(zapros, "accounts_login.html")
        return otvet
    else:
        login(zapros, pol)
        otvet=redirect("glavnai")
        return otvet
    

def exet(zapros):
    logout(zapros) 
    otvet=redirect("vxod")
    return otvet



def registr(zapros):
    otvet=render(zapros, "registr.html")
    return otvet


def proverka_reg(zapros):
    name=zapros.POST["login"]
    pass1=zapros.POST["pass1"]
    pass2=zapros.POST["pass2"]

    pol_name=models.Polzevotel.objects.filter(username=name)
    if len(pol_name)==1:
        est_pol="такой пользователь существует"
        otvet=render(zapros, "registr.html", {"est_pol":est_pol})
        return otvet

    if pass1==pass2:
        models.Polzevotel.objects.create_user(username=name, password=pass1)
        otvet=redirect("vxod")
        return otvet
    else:
        not_pas="не правельно ведён пароль"
        otvet=render(zapros, "registr.html", {"text":not_pas, "name":name} )
        return otvet


