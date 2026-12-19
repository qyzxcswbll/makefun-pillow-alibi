import os
line = "I didn't make you late; I held an emergency meeting with your dreams, and every single one voted to keep you."
print(line)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
