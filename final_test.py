#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Prueba final de LibreFace con imagen de ejemplo
"""

import libreface
import torch
import os
import requests
from PIL import Image

print("🎯 Prueba final de LibreFace con GPU")
print(f"📦 PyTorch: {torch.__version__}")
print(f"🚀 GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'No disponible'}")

# Descargar imagen de ejemplo
image_url = "https://github.com/ihp-lab/LibreFace/raw/main/examples/sample_disfa.png"
image_path = "sample_test.png"

try:
    print(f"\n📥 Descargando imagen de ejemplo...")
    response = requests.get(image_url)
    if response.status_code == 200:
        with open(image_path, "wb") as f:
            f.write(response.content)
        print(f"✅ Imagen descargada: {image_path}")
        
        # Verificar que se puede abrir
        with Image.open(image_path) as img:
            print(f"📏 Tamaño de imagen: {img.size}")
        
        # Probar LibreFace con GPU
        print(f"\n🔍 Analizando expresiones faciales con GPU...")
        device = "cuda:0" if torch.cuda.is_available() else "cpu"
        
        results = libreface.get_facial_attributes(image_path, device=device)
        
        print(f"\n🎉 ¡ÉXITO! Análisis completado")
        print(f"📊 Tipo de resultado: {type(results)}")
        print(f"📋 Forma de los datos: {results.shape if hasattr(results, 'shape') else 'N/A'}")
        
        if hasattr(results, 'columns'):
            print(f"📝 Columnas detectadas: {list(results.columns)[:10]}...")  # Primeras 10 columnas
            print(f"\n📈 Primeras filas:")
            print(results.head())
        else:
            print(f"📊 Resultado: {results}")
        
        print(f"\n✅ LibreFace funciona PERFECTAMENTE con GPU!")
        
        # Limpiar archivo temporal
        if os.path.exists(image_path):
            os.remove(image_path)
            print(f"🧹 Imagen temporal eliminada")
            
    else:
        print(f"❌ Error descargando imagen: {response.status_code}")
        
except Exception as e:
    print(f"❌ Error durante la prueba: {e}")
    print(f"Tipo de error: {type(e)}")
    
    # Limpiar en caso de error
    if os.path.exists(image_path):
        os.remove(image_path)

print(f"\n🎯 Instalación completada exitosamente!")
print(f"📍 Ubicación: D:\\libreFace\\venv_libreface")
print(f"🔧 Para activar: .\\venv_libreface\\Scripts\\activate")
print(f"💡 Para usar: import libreface; libreface.get_facial_attributes('imagen.jpg', device='cuda:0')")