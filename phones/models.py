from django.db import models
from django.template.defaultfilters import slugify


class Phone(models.Model):
    """
    Модель телефона с основными характеристиками
    """
    id = models.AutoField(primary_key=True)  # Основное поле id
    name = models.CharField(max_length=100)  # Название устройства
    price = models.DecimalField(max_digits=8, decimal_places=2)  # Цена товара
    image = models.URLField()  # Изображение продукта
    release_date = models.DateField()  # Дата выпуска
    lte_exists = models.BooleanField(default=False)  # Наличие LTE-модуля
    slug = models.SlugField(unique=True, blank=True)  # Автоматически генерируемый слуг

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)  # Генерация слуга из названия перед сохранением объекта
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name}"