import fermatrica
import fermatrica_utils
import fermatrica_rep
import inspect

print("=== fermatrica contents ===")
for name, obj in inspect.getmembers(fermatrica):
    print(name)

print("\n=== fermatrica_utils contents ===")
for name, obj in inspect.getmembers(fermatrica_utils):
    print(name)

print("\n=== fermatrica_rep contents ===")
for name, obj in inspect.getmembers(fermatrica_rep):
    print(name)