import os
from datetime import date
import yaml
import re
from Library.FA_inventory import Conceptos


class MinimumViableProductManager:
    def __init__(self):
        self.folder_root = os.getcwd()
        self.working_folder = os.path.join(self.folder_root, "Local Data")
        os.makedirs(self.working_folder, exist_ok=True)
        yaml_path = os.path.join(self.working_folder, 'config.yaml')
        self.data_access = self.variables_loading(yaml_path)
        self.TODAY = date.today()

    def variables_loading(self, yaml_path):
        default_string = """
Usuario: 'tu_usuario'
Contraseña: 'tu_contraseña'
Host: 'tu_host'
Puerto: 'tu_puerto'
"""
        # Check if file exists
        if not os.path.exists(yaml_path):
            # Create file with default content
            with open(yaml_path, 'w') as f:
                f.write(default_string)
            print(f"\n⚠️ El archivo de configuración no existe. Se ha creado uno nuevo en:\n{yaml_path}")
            print("Por favor, edita el archivo y completa tus datos antes de continuar.")
            input("Presiona Enter cuando hayas terminado de editar el archivo...")
        
        # Load the YAML file
        with open(yaml_path, 'r') as f:
            data_access = yaml.safe_load(f)
        # Check for new keys in YAML
        default_keys = set(re.findall(r"^(\w+):", default_string, re.MULTILINE))
        yaml_keys = set(data_access.keys())
        extra_keys = yaml_keys - default_keys
        if extra_keys:
            print(f"\n\t⚠️ Se han detectado nuevas claves en el archivo YAML: {extra_keys}")
            print("Actualiza 'default_string' para incluir estas claves y asegurar la correcta inicialización en nuevos despliegues.")

        return data_access
    
    def run(self):
        """Administración mínima de información para un producto mínimo viable."""
        while True:
            choice = input(
                "Elige: \n\t1) para la información bancaria  o \n\t2) para el módulo de presupuestos\n\t3) Módulo de control de activo fijo \n\t4) Completar conceptos \n\t5) Ejecutar SQLs\n\t0) para salir\n"
            ).strip()
            if choice == "1":
                print("\n🚀 Iniciando la generación de información bancaria para su posterior minería...")           
                
            elif choice == "2":
                print("\n🚀 Iniciando la generación de partidas presupuestarias...")
                
            elif choice == "3":
                conceptos = Conceptos()
                conceptos.Fixed_Asset_Management()

            elif choice == "4": 
                print("\n🚀 Iniciando la actualización de conceptos...")
                
            elif choice == "5":
                print("\n🚀 Ejecutando queries")


            elif choice == "0":
                print("👋 ¡Hasta luego!")
                break
            else:
                print("\n⚠️ Elige una opción válida (1, 2, o 0). Inténtalo de nuevo.\n")


if __name__ == "__main__":
    app = MinimumViableProductManager()
    app.run()

