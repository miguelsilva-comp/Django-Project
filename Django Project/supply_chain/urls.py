from django.urls import path

from . import views

app_name = "supply_chain"

urlpatterns = [
    path('', views.index, name='index'),
    path('councils', views.all_councils, name='councils'),
    path('<slug:slug>/', views.detail_council, name='detail'),
    path('about', views.about, name='about'),
    path('contact_us', views.contact, name='contact'),
    path('search/councils/', views.council_search, name='council-search'),

]
