import csv
from datetime import datetime

from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    help = 'Импорт телефонов из CSV'

    def add_arguments(self, parser):
        parser.add_argument(
            '--file_path',
            type=str,
            default='phones.csv',
            help='Путь к CSV-файлу с телефонами.'
        )

    def handle(self, *args, **options):
        file_path = options['file_path']

        try:
            with open(file_path, newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file, delimiter=';')

                for row in reader:
                    phone_data = {
                        'name': row.get('name'),
                        'price': float(row.get('price')),  # Преобразуем цену в float
                        'image': row.get('image'),
                        'release_date': datetime.strptime(row.get('release_date'), '%Y-%m-%d').date(),
                        # Приводим дату к формату date
                        'lte_exists': row.get('lte_exists').lower() == 'true',  # Правильная обработка булевых значений
                    }

                    # Сохранение объекта Phone
                    phone = Phone(**phone_data)
                    phone.save()

            self.stdout.write(self.style.SUCCESS(f'Данные импортированы успешно.'))
        except Exception as e:
            self.stderr.write(self.style.ERROR(f'Ошибка импорта: {e}'))
