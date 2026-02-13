import os
import sys
from pathlib import Path

def rename_files_in_folder(folder_path, template):
    """
    Renombra todos los archivos en una carpeta usando un template.
    
    Args:
        folder_path: Ruta de la carpeta con los archivos
        template: Template del nombre (ej: "07.XX_vj_kira_close")
                 donde XX será reemplazado por números incrementales
    """
    # Verificar que la carpeta existe
    if not os.path.exists(folder_path):
        print(f"❌ Error: La carpeta '{folder_path}' no existe.")
        return
    
    # Verificar que el template contiene XX
    if "XX" not in template:
        print("❌ Error: El template debe contener 'XX' para la numeración.")
        return
    
    # Obtener todos los archivos en la carpeta (ordenados)
    files = sorted([f for f in os.listdir(folder_path) 
                   if os.path.isfile(os.path.join(folder_path, f))])
    
    if not files:
        print(f"⚠️  No se encontraron archivos en '{folder_path}'")
        return
    
    print(f"\n📁 Carpeta: {folder_path}")
    print(f"📝 Template: {template}")
    print(f"📊 Total de archivos: {len(files)}")
    print("\n" + "="*60)
    
    # Mostrar preview de los cambios
    print("\n🔍 PREVIEW DE CAMBIOS:")
    print("-"*60)
    for i, filename in enumerate(files, start=1):
        old_path = os.path.join(folder_path, filename)
        extension = os.path.splitext(filename)[1]
        
        # Reemplazar XX con el número incremental (con ceros a la izquierda)
        new_name = template.replace("XX", f"{i:02d}") + extension
        new_path = os.path.join(folder_path, new_name)
        
        print(f"{i:2d}. {filename:40s} → {new_name}")
    
    print("-"*60)
    
    # Confirmar antes de renombrar
    response = input("\n¿Deseas continuar con el renombrado? (s/n): ").strip().lower()
    
    if response != 's':
        print("❌ Operación cancelada.")
        return
    
    # Renombrar archivos
    print("\n🔄 Renombrando archivos...")
    renamed_count = 0
    errors = []
    
    for i, filename in enumerate(files, start=1):
        old_path = os.path.join(folder_path, filename)
        extension = os.path.splitext(filename)[1]
        
        # Reemplazar XX con el número incremental
        new_name = template.replace("XX", f"{i:02d}") + extension
        new_path = os.path.join(folder_path, new_name)
        
        try:
            # Evitar sobrescribir archivos existentes
            if os.path.exists(new_path) and old_path != new_path:
                print(f"⚠️  Saltando '{filename}': '{new_name}' ya existe")
                continue
            
            os.rename(old_path, new_path)
            renamed_count += 1
            print(f"✅ {filename} → {new_name}")
        except Exception as e:
            errors.append(f"❌ Error renombrando '{filename}': {e}")
    
    # Resumen
    print("\n" + "="*60)
    print(f"✅ Archivos renombrados exitosamente: {renamed_count}/{len(files)}")
    
    if errors:
        print("\n⚠️  ERRORES:")
        for error in errors:
            print(error)

def main():
    print("="*60)
    print("  RENOMBRADOR DE ARCHIVOS - STABLE DIFFUSION")
    print("="*60)
    
    # Verificar si se pasaron argumentos de línea de comandos
    if len(sys.argv) == 3:
        folder_path = sys.argv[1]
        template = sys.argv[2]
        print(f"\n📁 Carpeta: {folder_path}")
        print(f"📝 Template: {template}")
    else:
        # Solicitar la carpeta
        default_folder = input("\n📁 Ingresa la ruta de la carpeta (Enter para usar carpeta actual): ").strip()
        
        if not default_folder:
            folder_path = os.getcwd()
        else:
            folder_path = default_folder
        
        # Verificar que la carpeta existe
        if not os.path.exists(folder_path):
            print(f"❌ Error: La carpeta '{folder_path}' no existe.")
            return
        
        # Solicitar el template
        template = input("\n📝 Ingresa el template del nombre (ej: 07.XX_vj_kira_close): ").strip()
        
        if not template:
            print("❌ Error: Debes proporcionar un template.")
            return
    
    # Ejecutar el renombrado
    rename_files_in_folder(folder_path, template)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Operación cancelada por el usuario.")
        sys.exit(0)
