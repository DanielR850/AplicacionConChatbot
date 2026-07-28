from AI.asistente_documental import AsistenteDocumental


def main() -> None:
    asistente = AsistenteDocumental()

    conectado, mensaje = asistente.comprobar_disponibilidad()
    print(mensaje)

    if not conectado:
        return

    print("\nPrimera respuesta:")
    print(
        asistente.responder(
            "Hola, ¿cuál es tu función dentro de esta aplicación?"
        )
    )

    print("\nSegunda respuesta:")
    print(
        asistente.responder(
            "Resume tu respuesta anterior en cinco palabras."
        )
    )


if __name__ == "__main__":
    main()