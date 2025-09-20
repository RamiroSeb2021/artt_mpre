#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script de verificación de LibreFace con GPU
"""

print("🔍 Verificando instalación de LibreFace...")

try:
    import libreface
    print("✅ LibreFace importado correctamente!")
except ImportError as e:
    print(f"❌ Error al importar LibreFace: {e}")
    exit(1)

try:
    import torch
    print(f"✅ PyTorch versión: {torch.__version__}")
    
    if torch.cuda.is_available():
        print(f"✅ CUDA disponible: {torch.cuda.is_available()}")
        print(f"🚀 GPU detectada: {torch.cuda.get_device_name(0)}")
        print(f"💾 Memoria GPU: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
        device = "cuda:0"
    else:
        print("⚠️  CUDA no disponible, usando CPU")
        device = "cpu"
        
    print(f"🔧 Dispositivo configurado: {device}")
    
except Exception as e:
    print(f"❌ Error con PyTorch: {e}")

# Verificar funciones de LibreFace
try:
    print("\n📋 Funciones disponibles en LibreFace:")
    for attr in dir(libreface):
        if not attr.startswith('_'):
            print(f"  - {attr}")
    
    if hasattr(libreface, 'get_facial_attributes'):
        print("\n✅ Función principal 'get_facial_attributes' disponible")
    else:
        print("\n❌ Función principal no encontrada")
        
except Exception as e:
    print(f"❌ Error verificando funciones: {e}")

print("\n🎯 LibreFace está listo para usar!")
print(f"💡 Ejemplo de uso:")
print(f"   results = libreface.get_facial_attributes('imagen.jpg', device='{device}')")