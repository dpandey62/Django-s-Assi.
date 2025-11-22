import threading
import time
from django.http import JsonResponse
from django.db import transaction
from .models import Item

def home(request):
    return JsonResponse({
        "message": "Django Signals Demo Running 🚀",
        "endpoints": [
            "/sync-test/",
            "/thread-test/",
            "/transaction-test/"
        ]
    })


def sync_test(request):
    print('[views] sync_test: started')
    start = time.time()
    Item.objects.create(name='sync_test_item')
    elapsed = time.time() - start
    print(f'[views] sync_test: finished (elapsed={elapsed:.3f}s)')
    return JsonResponse({'status': 'ok', 'elapsed': elapsed})

def thread_test(request):
    print(f'[views] thread_test: view_thread={threading.current_thread().name}')
    Item.objects.create(name='thread_test_item')
    return JsonResponse({'status': 'ok'})

def transaction_test(request):
    from django.db import transaction
    try:
        with transaction.atomic():
            # create an item that will trigger signal exception and cause rollback
            Item.objects.create(name='__RAISE_IN_SIGNAL__')
    except Exception as e:
        print('[views] transaction_test: caught exception from signal ->', repr(e))

    count = Item.objects.count()
    return JsonResponse({'status': 'ok', 'items_in_db': count})
