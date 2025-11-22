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

## 🚀 QUESTION 1 — Are Django Signals sync or async?
✔ Correct Answer: Django signals are synchronous by default

Your handler executes before the caller continues.

 ✅ Code That PROVES IT
 
core/models.py

core/signals.py

core/views.py

 ✔ Conclusion:

The view waits for the signal → Django signals are synchronous by default.

# 🚀 QUESTION 2 — Do Django Signals run on the same thread?

✔ Correct Answer: YES. Signals run in the same thread as the caller.

✅ Code that PROVES IT

Modify the signal handler:

core/signals.py

core/views.py
✔ Conclusion:

Signal handler runs in same thread as the view.

# QUESTION 3 — Do Django Signals run inside same DB transaction?

Correct Answer: YES, signals execute inside the same DB transaction by default.

Proof using forced error rollback

core/signals.py

core/views.py

✔ Conclusion:

Because the signal raised inside the atomic() block, the item was NOT saved, proving signals execute inside the same DB transaction.
