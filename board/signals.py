from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.models import User
from .models import Response

@receiver(post_save, sender=Response)
def notify_advertisement_author(sender, instance, created, **kwargs):
    if created:
        # Уведомляем автора объявления о новом отклике
        subject = f'Новый отклик на ваше объявление: {instance.advertisement.title}'
        message = f'''
Пользователь {instance.author.username} оставил отклик на ваше объявление "{instance.advertisement.title}".

Текст отклика:
{instance.text}

Для управления откликами перейдите в раздел "Мои отклики":
http://127.0.0.1:8000/my-responses/
'''
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [instance.advertisement.author.email],
            fail_silently=False,
        )

@receiver(post_save, sender=Response)
def notify_response_accepted(sender, instance, **kwargs):
    if instance.is_accepted:
        # Уведомляем автора отклика, что его отклик приняли
        subject = f'Ваш отклик принят: {instance.advertisement.title}'
        message = f'''
Автор объявления "{instance.advertisement.title}" принял ваш отклик.

Текст вашего отклика:
{instance.text}

Поздравляем! Теперь вы можете связаться с автором для дальнейшего общения.
'''
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [instance.author.email],
            fail_silently=False,
        )