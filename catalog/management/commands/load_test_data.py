"""Кастомная команда для загрузки тестовых данных каталога и блога."""

from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction

from blog.models import BlogPost
from catalog.models import Category, Product


class Command(BaseCommand):
    """Очищает данные и загружает категории, продукты и записи блога."""

    help = (
        "Удаляет существующие данные и загружает тестовые категории, "
        "продукты и записи блога."
    )

    @transaction.atomic
    def handle(self, *args, **options):
        deleted_products, _ = Product.objects.all().delete()
        deleted_categories, _ = Category.objects.all().delete()
        deleted_posts, _ = BlogPost.objects.all().delete()

        self.stdout.write(
            f"Удалено объектов: продуктов — {deleted_products}, "
            f"категорий — {deleted_categories}, записей блога — {deleted_posts}."
        )

        call_command("loaddata", "categories.json", verbosity=0)
        call_command("loaddata", "products.json", verbosity=0)
        call_command("loaddata", "blog_posts.json", verbosity=0)

        self.stdout.write(
            self.style.SUCCESS(
                f"Загрузка завершена: категорий — {Category.objects.count()}, "
                f"продуктов — {Product.objects.count()}, "
                f"записей блога — {BlogPost.objects.count()}."
            )
        )
