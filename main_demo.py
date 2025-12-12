# main_demo.py
from src.core.models import CotizacionRequest
from src.core.engine import procesar_cotizacion


def main():
    req = CotizacionRequest(
        nombre_cliente="Juan Perez",
        email_cliente="juan@example.com",
        patente="ABC123",
        marca="VW",
        modelo="Golf",
        anio=2020,
        uso="particular",
        zona="CABA",
        suma_asegurada=5000000.0,
    )

    opciones, audit = procesar_cotizacion(req)

    print("Opciones de cotización:")
    for o in opciones:
        print(f"- {o.compania} | {o.plan} | Prima: {o.prima}")

    print("\nAuditoría:")
    print(f"Reglas aplicadas: {audit.reglas_aplicadas}")
    print(f"Versión de reglas: {audit.version_reglas}")


if __name__ == "__main__":
    main()
