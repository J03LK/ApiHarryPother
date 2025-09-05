import requests
from django.conf import settings
from .models import Character

class PotterAPIService:
    BASE_URL = "https://potterapi-fedeperin.vercel.app/es/characters"
    
    @classmethod
    def fetch_and_save_characters(cls):
        """Obtiene personajes de la API y los guarda en la base de datos"""
        try:
            response = requests.get(cls.BASE_URL)
            response.raise_for_status()
            characters_data = response.json()
            
            for char_data in characters_data:
                character, created = Character.objects.get_or_create(
                    potter_id=str(char_data.get('index', '')),
                    defaults={
                        'fullname': char_data.get('fullName', ''),
                        'nickname': char_data.get('nickname', ''),
                        'hogwarts_house': char_data.get('hogwartsHouse', ''),
                        'interpreted_by': char_data.get('interpretedBy', ''),
                        'children': char_data.get('children', []),
                        'image_url': char_data.get('image', ''),
                        'birth_date': char_data.get('birthdate', ''),
                    }
                )
                
                if created:
                    print(f"Personaje creado: {character.fullname}")
            
            return True
            
        except requests.RequestException as e:
            print(f"Error al obtener datos de la API: {e}")
            return False
    
    @classmethod
    def get_character_detail_from_api(cls, character_id):
        """Obtiene detalles específicos de un personaje desde la API"""
        try:
            url = f"{cls.BASE_URL}/{character_id}"
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error al obtener detalles del personaje: {e}")
            return None