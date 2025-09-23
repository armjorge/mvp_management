import os

class Conceptos:
    def __init__(self):
        self.folder_root = os.getcwd() 
        pass  # Si no hay inicialización, usa pass

    def Fixed_Asset_Management(self):
        print("Módulo de administración de activo fijo")

if __name__ == "__main__":
    folder_root = os.getcwd()
    Conceptos().Fixed_Asset_Management()