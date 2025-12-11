from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator

from .models import Council

from .models import Project

from .models import Bidder


def index(request):
    councils = Council.objects.count()
    projects = Project.objects.count()
    bidders = Bidder.objects.count()

    context = {
        'councils': councils,
        'projects': projects,
        'bidders': bidders,
    }
    return render(request, 'supply_chain/index.html',context)


def all_councils(request):
    councils = Council.objects.all()
    project = Project.objects.last()
    paginator = Paginator(councils, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'councils': councils,
        'project': project,
        'page_obj': page_obj,
    }

    return render(request, 'supply_chain/all_councils_list.html',context)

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





def council_search(request):
    query = request.GET.get("q", "").strip()


    if not query:
        messages.error(request, "Please enter a council name.")
        return redirect('supply_chain:index')


    council = Council.objects.filter(name__icontains=query).first()

    if council:
        return redirect('supply_chain:detail', slug=council.slug)

    messages.error(request, "No results found.")
    return redirect('supply_chain:index')






