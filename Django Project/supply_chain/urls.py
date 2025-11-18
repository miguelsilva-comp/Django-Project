from django.urls import path

from . import views

app_name = "supply_chain"

urlpatterns = [
    path('', views.hello_world_index, name='index'),
    path('councils', views.all_councils, name='councils'),
    path('<int:council_id>/', views.detail_council, name='detail'),
]
