import threading
import time
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Item
from django.db import transaction

# Signal to demonstrate synchronous blocking behavior
@receiver(post_save, sender=Item)
def slow_signal(sender, instance, created, **kwargs):
    print('[signals] slow_signal: started (will sleep 3s)')
    time.sleep(3)
    print('[signals] slow_signal: finished')

# Signal to demonstrate same-thread behavior
@receiver(post_save, sender=Item)
def thread_signal(sender, instance, created, **kwargs):
    print(f'[signals] thread_signal: thread={threading.current_thread().name}')

# Signal to demonstrate transaction behavior
@receiver(post_save, sender=Item)
def transaction_signal(sender, instance, created, **kwargs):
    print('[signals] transaction_signal: running; now raising Exception to force rollback if inside transaction')
    # raise a specific exception only when a flag on instance name is set
    if instance.name == '__RAISE_IN_SIGNAL__':
        raise RuntimeError('Intentional error from signal to test transaction rollback')
