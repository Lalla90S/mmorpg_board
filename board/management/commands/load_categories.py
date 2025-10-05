from django.core.management.base import BaseCommand
from board.models import Category


class Command(BaseCommand):
    help = 'Load initial MMORPG categories'

    def handle(self, *args, **options):
        categories = [
            'Танки', 'Хилы', 'ДД', 'Торговцы', 'Гилдмастеры',
            'Квестгиверы', 'Кузнецы', 'Кожевники', 'Зельевары', 'Мастера заклинаний'
        ]

        for category_name in categories:
            Category.objects.get_or_create(name=category_name)
            self.stdout.write(f'Created category: {category_name}')

        self.stdout.write(
            self.style.SUCCESS('Successfully loaded all categories!')
        )