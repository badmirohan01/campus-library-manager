# Library Manager

## Requirements

- Python 3.12 or later
- No external packages are required.

Run the program with:

```powershell
python main.py
```

The program writes its formatted run summary to `output.txt` in the same folder.

## Questions

### Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because every library item must provide its own `late_fee()` implementation, but the parent class cannot define one correct rate for all item types. If `DVD` does not implement `late_fee()`, it remains abstract and Python raises a `TypeError` when you try to create a `DVD` object.

### What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` from outside the class raises an `AttributeError` because Python name-mangles double-underscore attributes inside the class. `is_available()` is the public method for checking availability without accessing the item's internal attribute directly.

### What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute shared by all library items, and it tracks the total number created. `self.title` is an instance attribute, so each item object has its own title.
