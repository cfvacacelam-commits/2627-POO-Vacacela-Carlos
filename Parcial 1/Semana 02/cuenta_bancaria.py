class CuentaBancaria:
    """Representa una cuenta bancaria del mundo real."""

    def __init__(self, titular, numero_cuenta, saldo_inicial=0.0):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial

    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Depósito exitoso. Nuevo saldo: ${self.saldo:.2f}")
        else:
            print("La cantidad del depósito debe ser mayor que cero.")

    def retirar(self, cantidad):
        if cantidad <= 0:
            print("La cantidad del retiro debe ser mayor que cero.")
        elif cantidad > self.saldo:
            print("Fondos insuficientes.")
        else:
            self.saldo -= cantidad
            print(f"Retiro exitoso. Nuevo saldo: ${self.saldo:.2f}")

    def mostrar_informacion(self):
        print(f"Titular: {self.titular}")
        print(f"Número de cuenta: {self.numero_cuenta}")
        print(f"Saldo: ${self.saldo:.2f}")


cuenta_carlos = CuentaBancaria("Carlos Vacacela", "001-123456", 500.00)
cuenta_ana = CuentaBancaria("Ana Pérez", "002-654321", 300.00)

print("=== Cuenta 1 ===")
cuenta_carlos.mostrar_informacion()
cuenta_carlos.depositar(150.00)
cuenta_carlos.retirar(75.00)

print("\n=== Cuenta 2 ===")
cuenta_ana.mostrar_informacion()
cuenta_ana.depositar(50.00)
cuenta_ana.retirar(400.00)
