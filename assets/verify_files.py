import os

assets_dir = 'assets'
print(f"Checking directory: {os.path.abspath(assets_dir)}")

if not os.path.exists(assets_dir):
    print("FATAL ERROR: 'assets' folder not found! Create one in your project root.")
else:
    files = os.listdir(assets_dir)
    print(f"Found {len(files)} files in assets folder:")
    for f in files:
        print(f" - {f}")

# Check for .png vs .jpg
for f in files:
    if f.lower().endswith('.png'):
        print(f"WARNING: File {f} is a .png. Your code expects .jpg!")