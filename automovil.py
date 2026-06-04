class Automovil:
    def __init__(self, marca: str, modelo: str, color: str):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.encendido = False

    def encender(self):
        if not self.encendido:
            self.encendido = True
            print(f"El {self.marca} {self.modelo} se ha encendido.")
        else:
            print(f"El {self.marca} {self.modelo} ya estaba encendido.")

    def mostrar_informacion(self):
        estado = "Encendido" if self.encendido else "Apagado"
        print(f"Marca: {self.marca} | Modelo: {self.modelo} | Color: {self.color} | Estado: {estado}")

if __name__ == "__main__":
    auto_deportivo = Automovil("Ferrari", "F8 Tributo", "Rojo")
    auto_familiar = Automovil("Toyota", "RAV4", "Gris")

    auto_deportivo.mostrar_informacion()
    auto_deportivo.encender()
    auto_familiar.mostrar_informacion()