from django.urls import path
from . import views

app_name = 'characters'

urlpatterns = [
    path('', views.CharacterListView.as_view(), name='character_list'),
    path('personaje/<int:character_id>/', views.CharacterDetailView.as_view(), name='character_detail'),
    path('sync/', views.sync_characters, name='sync_characters'),
]