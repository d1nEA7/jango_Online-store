from django.core.cache import cache
from catalog.models import Product
from config.settings import CACHE_ENABLED


def get_products_from_cache():
    """Получаем данные из кэша по продуктам, если кэш пустой, получает данные из бд."""
    if not CACHE_ENABLED:
        return Product.objects.all()

    key = "product_list"
    products = cache.get(key)

    if products is None:
        # Берем данные из БД и превращаем их в обычный список (list)
        # Обязательно добавляем timeout (например, 1 час), иначе кэш будет храниться вечно
        products = list(Product.objects.all())
        cache.set(key, products, timeout=60 * 60)

    return products


def get_products_by_category(category_id):
    """Возвращает список всех продуктов в указанной категории."""
    return Product.objects.filter(category_id=category_id)