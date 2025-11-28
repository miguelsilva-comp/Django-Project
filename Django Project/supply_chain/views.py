from django.http import HttpResponse
from django.shortcuts import render

from .models import Council

from .models import Project


def index(request):
    return render(request, 'supply_chain/index.html')


def all_councils(request):
    councils = Council.objects.all()
    project = Project.objects.last()

    context = {
        'councils': councils,
        'project': project,
    }

    return render(request, 'supply_chain/all_councils_list.html', context)

def detail_council(request, council_id):
    council = Council.objects.get(id=council_id)
    projects = Project.objects.filter(council=council)
    context = {
        'council': council,
        'projects': projects,
    }




    return render(request, 'supply_chain/detail_council.html', context)


