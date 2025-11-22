# signals_demo

Minimal Django project to demonstrate properties of Django signals (synchronous, same-thread, transactional)
and a simple Rectangle iterable class.

## Setup

1. Create and activate a virtualenv (recommended).
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Run migrations:
   ```
   python manage.py migrate
   ```
4. Run the development server:
   ```
   python manage.py runserver
   ```
5. Endpoints:
   - `/sync-test/` : Demonstrates that signals block (handler sleeps 3 seconds).
   - `/thread-test/`: Demonstrates that signal runs on the same thread as the view.
   - `/transaction-test/`: Demonstrates that a signal that raises inside a transaction triggers rollback.

## Tests

Run:

```
python manage.py test
```

```
python manage.py runserver
```

## Rectangle class

File: `core/rectangle.py`

Example usage:

```py
from core.rectangle import Rectangle
r = Rectangle(10, 5)
for x in r:
    print(x)
# {'length': 10}
# {'width': 5}
```
