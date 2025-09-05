from django.core.management.base import BaseCommand
from characters.services import PotterAPIService

class Command(BaseCommand):
    help = 'Sincroniza personajes desde la API de Harry Potter'

    def handle(self, *args, **options):
        self.stdout.write('Iniciando sincronización de personajes...')
        
        success = PotterAPIService.fetch_and_save_characters()
        
        if success:
            self.stdout.write(
                self.style.SUCCESS('Personajes sincronizados exitosamente!')
            )
        else:
            self.stdout.write(
                self.style.ERROR('Error al sincronizar personajes.')
            )