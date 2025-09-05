from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.views.generic import ListView, DetailView
from django.http import JsonResponse
from django.contrib import messages
from .models import Character
from .services import PotterAPIService

class CharacterListView(ListView):
    model = Character
    template_name = 'characters/character_list.html'
    context_object_name = 'characters'
    paginate_by = 12  # 12 personajes por página
    
    def get_queryset(self):
        # Si no hay personajes en la BD, obtenerlos de la API
        if not Character.objects.exists():
            PotterAPIService.fetch_and_save_characters()
        
        queryset = Character.objects.all()
        
        # Filtro por casa si se especifica
        house = self.request.GET.get('house')
        if house:
            queryset = queryset.filter(hogwarts_house__icontains=house)
            
        # Búsqueda por nombre
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(fullname__icontains=search)
            
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['houses'] = ['Gryffindor', 'Slytherin', 'Ravenclaw', 'Hufflepuff']
        context['current_house'] = self.request.GET.get('house', '')
        context['current_search'] = self.request.GET.get('search', '')
        return context

class CharacterDetailView(DetailView):
    model = Character
    template_name = 'characters/character_detail.html'
    context_object_name = 'character'
    pk_url_kwarg = 'character_id'

def sync_characters(request):
    """Vista para sincronizar personajes desde la API"""
    if request.method == 'POST':
        success = PotterAPIService.fetch_and_save_characters()
        if success:
            messages.success(request, '¡Personajes sincronizados exitosamente!')
        else:
            messages.error(request, 'Error al sincronizar personajes.')
    
    return JsonResponse({'success': success if 'success' in locals() else False})