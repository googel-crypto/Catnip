import os

pfad = os.path.expanduser("~/.cache/catnip/sunbeams/config.py")

with open(pfad, "rb") as f:
    daten = f.read()

# Hex statt roher Bytes, sir — sonst zerlegt es uns die Konsole
print(daten.hex())
