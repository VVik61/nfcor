import os
import json
from django.core.management.base import BaseCommand
from django.core.serializers import serialize
from django.db import models
from django.conf import settings

# Импорт моделей из всех приложений проекта
from users.models import User
from anketa.models import Anketa, Question
from core.models import MenuItem
from messaging.models import PrivateMessage
# Импортируйте другие модели, если они есть и нужны для экспорта
# from blog.models import Post, Comment  # Пример для будущего приложения blog

class Command(BaseCommand):
    help = 'Экспортирует данные всех ключевых моделей проекта в отдельные JSON-файлы.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--output-dir',
            type=str,
            default='db_export',
            help='Директория для сохранения JSON-файлов (по умолчанию: db_export)',
        )

    def handle(self, *args, **options):
        output_dir = options['output_dir']
        verbosity = options['verbosity']

        # Создаем целевую директорию, если её не существует
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            if verbosity > 1:
                self.stdout.write(f"Создана директория '{output_dir}'")

        # Словарь для определения, какие модели и в какие файлы экспортировать.
        # Ключ - имя файла (без расширения), Значение - модель Django.
        models_to_export = {
            'users_user': User,
            'anketa_question': Question,
            'anketa_anketa': Anketa,
            'core_menuitem': MenuItem,
            'messaging_privatemessage': PrivateMessage,
            # Дополните список при необходимости, используя правильные имена моделей.
            # 'auth_group': auth.models.Group,  # Пример для экспорта групп
            # 'auth_permission': auth.models.Permission, # Пример для экспорта прав
        }

        # Проходим по всем моделям в словаре
        for file_basename, model in models_to_export.items():
            try:
                # Получаем все объекты текущей модели
                queryset = model.objects.all()

                # Сериализуем QuerySet в формат JSON.
                # Параметр use_natural_foreign_keys пытается использовать читаемые ключи для связей,
                # но для этого модели должны иметь метод natural_key().
                # Параметр use_natural_primary_keys=False - используем обычные id.
                serialized_data = serialize(
                    'json',
                    queryset,
                    indent=4,
                    use_natural_foreign_keys=True,
                    use_natural_primary_keys=False
                )

                # Формируем полное имя файла
                filename = f"{file_basename}.json"
                file_path = os.path.join(output_dir, filename)

                # Записываем данные в файл
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(serialized_data)

                # Сообщение об успехе в зависимости от уровня детализации (verbosity)
                if verbosity > 0:
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'Успешно экспортировано {queryset.count()} записей из {model._meta.label} в файл {filename}'
                        )
                    )

            except Exception as e:
                # В случае любой ошибки выводим сообщение и продолжаем работу со следующей моделью
                self.stdout.write(
                    self.style.ERROR(
                        f'Ошибка при экспорте модели {model._meta.label}: {e}'
                    )
                )