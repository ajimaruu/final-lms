from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from .models import Course

@receiver([post_save, post_delete], sender=Course)
def clear_course_cache(sender, instance, **kwargs):
    """
    Fungsi ini akan otomatis dipanggil setiap kali 
    data Course disimpan (save) atau dihapus (delete).
    """
    print(f"Data Course berubah. Menghapus cache...")
    cache.clear()