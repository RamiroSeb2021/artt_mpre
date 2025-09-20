#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Prueba con CPU como fallback
"""

import libreface
import torch
import os
import requests
from PIL import Image

print("🔍 Prueba con CPU...")

# Imagen de ejemplo
image_url = "https://github.com/ihp-lab/LibreFace/raw/main/examples/sample_disfa.png"
image_path = "sample_cpu_test.png"

try:
    print(f"📥 Descargando imagen...")
    response = requests.get(image_url)
    if response.status_code == 200:
        with open(image_path, "wb") as f:
            f.write(response.content)
        
        print(f"🔍 Analizando con CPU...")
        results = libreface.get_facial_attributes(image_path, device="cpu")
        
        print(f"✅ ¡ÉXITO! LibreFace funciona correctamente")
        print(f"📊 Tipo: {type(results)}")
        if hasattr(results, 'shape'):
            print(f"📏 Forma: {results.shape}")
        
        # Limpiar
        os.remove(image_path)
        
except Exception as e:
    print(f"❌ Error: {e}")
    if os.path.exists(image_path):
        os.remove(image_path)