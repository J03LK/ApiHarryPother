from django.db import models

class Character(models.Model):
    # Campos únicos que no coincidirán con otros compañeros
    potter_id = models.CharField(max_length=100, unique=True)
    fullname = models.CharField(max_length=200)
    nickname = models.CharField(max_length=200, blank=True, null=True)
    hogwarts_house = models.CharField(max_length=100, blank=True, null=True)
    interpreted_by = models.CharField(max_length=200, blank=True, null=True)
    children = models.JSONField(default=list, blank=True)
    image_url = models.URLField(max_length=500, blank=True, null=True)
    birth_date = models.CharField(max_length=100, blank=True, null=True)
    
    # Campos adicionales únicos
    blood_status = models.CharField(max_length=100, blank=True, null=True)
    species = models.CharField(max_length=100, blank=True, null=True)
    patronus = models.CharField(max_length=100, blank=True, null=True)
    wand_wood = models.CharField(max_length=100, blank=True, null=True)
    wand_core = models.CharField(max_length=100, blank=True, null=True)
    boggart = models.CharField(max_length=200, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['fullname']
        verbose_name = "Personaje"
        verbose_name_plural = "Personajes"

    def __str__(self):
        return self.fullname

    def get_house_color(self):
        """Retorna el color de la casa para usar en templates"""
        colors = {
            'Gryffindor': '#740001',
            'Slytherin': '#1a472a',
            'Ravenclaw': '#0e1a40',
            'Hufflepuff': '#ecb939'
        }
        return colors.get(self.hogwarts_house, '#333333')