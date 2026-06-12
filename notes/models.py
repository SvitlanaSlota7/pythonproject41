from django.db import models

class Note(models.Model):
    # Категорії для вибору
    CATEGORY_CHOICES = [
        ('work', 'Робота'),
        ('personal', 'Особисте'),
        ('study', 'Навчання'),
        ('ideas', 'Ідеї'),
    ]

    title = models.CharField(max_length=200, verbose_name="Назва")
    text = models.TextField(verbose_name="Текст нотатки")
    reminder_time = models.DateTimeField(verbose_name="Час нагадування", null=True, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='personal', verbose_name="Категорія")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title