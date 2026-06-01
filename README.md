# Django Signals Demo

This project demonstrates Django signal behavior and includes a Python `Rectangle` class.

## Run the tests

1. Install Django:

   ```powershell
   python -m pip install -r requirements.txt
   ```

2. Run the core tests:

   ```powershell
   python manage.py test core
   ```

## What the tests prove

- Signals are executed synchronously by default.
- Signals run in the same thread as the caller.
- Signals run in the same database transaction as the caller by default.

## Rectangle class

The `Rectangle` class is defined in `core/rectangle.py` and can be iterated as:

```python
from core.rectangle import Rectangle
rect = Rectangle(length=5, width=3)
print(list(rect))
# [{'length': 5}, {'width': 3}]
```
"# Accknox" 
