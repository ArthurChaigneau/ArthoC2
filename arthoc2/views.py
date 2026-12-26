from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods, require_POST, require_GET
from django.http import HttpResponse, HttpResponseNotFound, JsonResponse
from .models import *
from datetime import timedelta
from django.utils import timezone
from django.contrib.auth.decorators import login_required
import json

# Create your views here.

@login_required
@require_GET
def index(request):
    rats = Rat.objects.all()
    recents = {}
    for rat in rats:
        recents[rat.iuc] = (
        timedelta(0) <= timezone.localtime() - rat.last_up
        < timedelta(minutes=5)
    )
    return render(request, 'index.html', {"rats": rats, "recents": recents})

@login_required
@require_POST
def delete_rat(request, iuc):
    Rat.objects.filter(iuc=iuc).delete()
    return redirect(index)

@login_required
@require_GET
def delete_rapports(request, id):
    Rapport.objects.filter(rat__iuc=id).delete()
    return redirect(rat, id=id)

@login_required
@require_GET
def delete_rapport(request,iuc, id):
    Rapport.objects.filter(id=id).delete()
    return redirect(rat, id=iuc)

@login_required
@require_GET
def rat(request, id):
    '''
    Affiche l'ensemble des rapports du rat correspondant à l'ID
    Puis permet de lancer des modules
    :param request:
    :param id:
    :return:
    '''
    rat = Rat.objects.get(iuc=id)
    recent = (
        timedelta(0) <= timezone.localtime() - rat.last_up
        < timedelta(minutes=5)
    )
    print(timezone.now(), timedelta(0), timezone.now() - rat.last_up)
    rapports = rat.rapports.all()
    modules = Module.objects.all()
    return render(request, 'rat.html', {'rat':rat, 'recent':recent, 'rapports':rapports, 'modules':modules})

@csrf_exempt
@require_POST
def health(request):
    try:
        payload = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {"error": "JSON invalide"},
            status=400
        )

    if not isinstance(payload, dict):
        return JsonResponse(
            {"error": "Format JSON invalide"},
            status=400
        )

    iuc = payload.get("iuc")
    timestamp = payload.get("time")
    user = payload.get("user")
    state = payload.get("state")

    if not isinstance(iuc, int) or isinstance(iuc, bool):
        return JsonResponse(
            {"error": "IUC invalide"},
            status=400
        )

    if timestamp is None or not isinstance(user, str):
        return JsonResponse(
            {"error": "Champs manquants"},
            status=400
        )

    if state != "UP":
        return JsonResponse(
            {"error": "État invalide"},
            status=400
        )
    nb_updated = Rat.objects.filter(iuc=iuc).update(last_up=timestamp)
    if nb_updated == 0:
        Rat.objects.create(iuc=iuc,user=user, first_up=timestamp, last_up=timestamp)

    return JsonResponse({
        "success": True,
        "iuc": iuc,
        "state": state
    })

@csrf_exempt
@require_POST
def rapport(request):
    payload = json.loads(request.body)
    rat_iuc = payload.get("iuc")
    rat = Rat.objects.get(iuc=rat_iuc)
    module = payload.get("module")
    retour = payload.get("data")
    rapport = Rapport.objects.create(
        rat=rat,
        module=module,
        retour=retour
    )
    return HttpResponse("<h1>Rapport done !/h1>")

@require_POST
def lancement_module(request, idrat, module_id):
    '''
    Modifie le fichier sur le github correspondant à l'id pour lancer un module avec les arguments renseignés
    :param request:
    :param idrat:
    :param module_id:
    :return:
    '''
    return HttpResponse("<h1>Module lancé!/h1>")