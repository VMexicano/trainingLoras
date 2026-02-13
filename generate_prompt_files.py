import os
import sys
from pathlib import Path
import re

def extract_base_number(filename):
    """
    Extrae el número base de un archivo (ej: '01' de '01.03_vj_kira_close.png')
    """
    match = re.match(r'^(\d+)\.', filename)
    if match:
        return match.group(1)
    return None

def find_base_prompt_file(base_number, prompt_folder):
    """
    Busca el archivo base de prompt correspondiente al número base.
    Ej: Para base_number='01', busca '01_vj_kira_close.txt' o '01_vj_kira_full.txt'
    """
    base_pattern = f"{base_number}_vj_kira_"
    
    for filename in os.listdir(prompt_folder):
        if filename.startswith(base_pattern) and filename.endswith('.txt'):
            return os.path.join(prompt_folder, filename)
    
    return None

def generate_prompt_files(image_folder, prompt_folder):
    """
    Genera archivos de texto 1:1 para cada imagen basándose en los archivos base de prompts.
    
    Args:
        image_folder: Carpeta con las imágenes
        prompt_folder: Carpeta con los archivos base de prompts
    """
    # Verificar que las carpetas existen
    if not os.path.exists(image_folder):
        print(f"❌ Error: La carpeta de imágenes '{image_folder}' no existe.")
        return
    
    if not os.path.exists(prompt_folder):
        print(f"❌ Error: La carpeta de prompts '{prompt_folder}' no existe.")
        return
    
    # Obtener todas las imágenes (ordenadas)
    images = sorted([f for f in os.listdir(image_folder) 
                    if os.path.isfile(os.path.join(image_folder, f)) 
                    and f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))])
    
    if not images:
        print(f"⚠️  No se encontraron imágenes en '{image_folder}'")
        return
    
    print("="*70)
    print("  GENERADOR DE ARCHIVOS DE PROMPTS 1:1")
    print("="*70)
    print(f"\n📁 Carpeta de imágenes: {image_folder}")
    print(f"📝 Carpeta de prompts base: {prompt_folder}")
    print(f"🖼️  Total de imágenes: {len(images)}")
    
    # Agrupar imágenes por número base
    grouped_images = {}
    for img in images:
        base_num = extract_base_number(img)
        if base_num:
            if base_num not in grouped_images:
                grouped_images[base_num] = []
            grouped_images[base_num].append(img)
        else:
            print(f"⚠️  Imagen ignorada (no coincide con patrón XX.XX): {img}")
    
    print(f"\n📊 Grupos encontrados: {len(grouped_images)}")
    print("="*70)
    
    # Mostrar preview de las operaciones
    print("\n🔍 PREVIEW DE OPERACIONES:")
    print("-"*70)
    
    operations = []
    for base_num in sorted(grouped_images.keys()):
        imgs = grouped_images[base_num]
        base_prompt_file = find_base_prompt_file(base_num, prompt_folder)
        
        if base_prompt_file:
            base_prompt_name = os.path.basename(base_prompt_file)
            print(f"\n📌 Grupo {base_num}: {len(imgs)} imagen(es) → Base: {base_prompt_name}")
            
            for img in imgs:
                txt_name = os.path.splitext(img)[0] + '.txt'
                operations.append({
                    'image': img,
                    'txt_file': txt_name,
                    'base_prompt': base_prompt_file,
                    'base_num': base_num
                })
                print(f"   ✓ {img} → {txt_name}")
        else:
            print(f"\n⚠️  Grupo {base_num}: {len(imgs)} imagen(es) → ❌ NO SE ENCONTRÓ ARCHIVO BASE")
            for img in imgs:
                print(f"   ✗ {img} → Sin archivo base")
    
    print("-"*70)
    
    if not operations:
        print("\n❌ No hay operaciones para realizar.")
        return
    
    # Confirmar
    response = input(f"\n¿Deseas generar {len(operations)} archivo(s) de texto? (s/n): ").strip().lower()
    
    if response != 's':
        print("❌ Operación cancelada.")
        return
    
    # Generar archivos
    print("\n🔄 Generando archivos de texto...")
    created_count = 0
    skipped_count = 0
    errors = []
    
    for op in operations:
        txt_path = os.path.join(image_folder, op['txt_file'])
        
        try:
            # Leer el contenido del archivo base
            with open(op['base_prompt'], 'r', encoding='utf-8') as f:
                content = f.read().strip()
            
            # Verificar si el archivo ya existe
            if os.path.exists(txt_path):
                print(f"⚠️  Saltando '{op['txt_file']}': ya existe")
                skipped_count += 1
                continue
            
            # Crear el archivo de texto
            with open(txt_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            created_count += 1
            print(f"✅ Creado: {op['txt_file']}")
            
        except Exception as e:
            error_msg = f"❌ Error creando '{op['txt_file']}': {e}"
            errors.append(error_msg)
            print(error_msg)
    
    # Resumen
    print("\n" + "="*70)
    print(f"✅ Archivos creados: {created_count}")
    print(f"⚠️  Archivos omitidos (ya existían): {skipped_count}")
    
    if errors:
        print(f"\n❌ Errores: {len(errors)}")
        for error in errors:
            print(f"   {error}")
    
    print("\n🎉 ¡Proceso completado!")

def main():
    print("="*70)
    print("  GENERADOR DE ARCHIVOS DE PROMPTS 1:1 - STABLE DIFFUSION")
    print("="*70)
    
    # Verificar argumentos de línea de comandos
    if len(sys.argv) == 3:
        image_folder = sys.argv[1]
        prompt_folder = sys.argv[2]
        print(f"\n📁 Carpeta de imágenes: {image_folder}")
        print(f"📝 Carpeta de prompts: {prompt_folder}")
    else:
        # Solicitar carpetas
        image_folder = input("\n📁 Ingresa la carpeta con las imágenes: ").strip()
        if not image_folder:
            print("❌ Error: Debes proporcionar la carpeta de imágenes.")
            return
        
        prompt_folder = input("📝 Ingresa la carpeta con los prompts base: ").strip()
        if not prompt_folder:
            print("❌ Error: Debes proporcionar la carpeta de prompts.")
            return
    
    # Ejecutar generación
    generate_prompt_files(image_folder, prompt_folder)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Operación cancelada por el usuario.")
        sys.exit(0)
