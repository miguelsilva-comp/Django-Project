from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404

from .models import Council

from .models import Project

from .models import Bidder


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

def detail_council(request, slug):
    council = get_object_or_404(Council,slug=slug)
    projects = Project.objects.filter(council=council)
    context = {
        'council': council,
        'projects': projects,
    }




    return render(request, 'supply_chain/detail_council.html', context)

def about(request):

    councils = Council.objects.order_by('-population').all()
    context = {
        'councils': councils,
    }
    return render(request, 'supply_chain/about.html', context)

def contact(request):

    councils = Council.objects.order_by('-name').all()
    bidders = Bidder.objects.select_related('project').order_by('project__title').all()


    context = {
        'councils': councils,
        'bidders': bidders,
    }
    return render(request, 'supply_chain/contact.html', context)


