from django.urls import path

from . import views

app_name = "supply_chain"

urlpatterns = [
    path('', views.index, name='index'),
    path('councils', views.all_councils, name='councils'),
    path('<int:council_id>/', views.detail_council, name='detail'),
    path('about', views.about, name='about'),
    path('contact_us', views.contact, name='contact'),
]
