from django.http import HttpResponse
from django.shortcuts import render

from .models import Council


def hello_world_index(request):
    return HttpResponse("Hello World! This is the main index of the Suppy Chain project")


def all_councils(request):
    councils = Council.objects.all()

    context = {
        'councils': councils,
    }

    return render(request, 'supply_chain/all_councils_list.html', context)

def detail_council(request, council_id):
    council = Council.objects.get(id=council_id)
    context = {
        'council': council,
    }
    return render(request, 'supply_chain/detail_council.html', context)


