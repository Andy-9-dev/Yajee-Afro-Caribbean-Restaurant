import base64
import os
from pathlib import Path

# Image files mapping
images = {
    'hero': 'hero.jpg',
    'about': 'about.jpg', 
    'gallery1': 'gallery1.jpg',
    'gallery2': 'gallery2.jpg',
    'gallery3': 'gallery3.jpg',
    'gallery4': 'gallery4.jpg',
    'gallery5': 'gallery5.jpg',
    'gallery6': 'gallery6.jpg'
}

base_path = Path(__file__).parent

for name, filename in images.items():
    filepath = base_path / filename
    if filepath.exists():
        with open(filepath, 'rb') as f:
            b64 = base64.b64encode(f.read()).decode()
            print(f"{name}=data:image/jpeg;base64,{b64[:50]}...")
    else:
        print(f"Missing: {filename}")
