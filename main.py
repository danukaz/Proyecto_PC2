import queries
from database import create_db, get_session
from seed import seed_data


def imprimir_separador(titulo: str) -> None:
    """Imprime un separador visual estético para la consola."""
    print(f"\n{'=' * 30}\n {titulo}\n{'=' * 30}")


def main() -> None:
    # 1. Inicializar la base de datos y poblar de forma idempotente
    print("Inicializando base de datos y aplicando seed...")
    create_db()

    # Abrimos la sesión usando el context manager para asegurar su cierre
    with get_session() as session:
        seed_data(session)
        print("¡Base de datos poblada con éxito!\n")

        ### EJECUCIÓN DE CONSULTAS

        # Consulta 1: Pokémon de alto nivel
        imprimir_separador("CONSULTA 1: Pokémon de alto nivel (Nivel >= 70)")
        for poke in queries.pokemon_alto_nivel(session, umbral=70):
            apodo_str = f" ('{poke.apodo}')" if poke.apodo else ""
            print(f"- {poke.nombre}{apodo_str} | Nivel: {poke.nivel}")

        # Consulta 2: Entrenadores campeones por región
        imprimir_separador("CONSULTA 2: Campeones en Kanto")
        for entrenador in queries.campeones_por_region(session, "Kanto"):
            print(
                f"- {entrenador.nombre} | "
                f"Insignias: {entrenador.insignias} | "
                f"Campeón: {entrenador.es_campeon}"
            )

        # Consulta 3: Pokémon shiny con apodo
        imprimir_separador("CONSULTA 3: Pokémon Shiny con Apodo")
        for p_nom, p_apo, p_niv, e_nom in queries.shiny_con_apodo(session):
            print(f"- {p_nom} (Apodo: {p_apo}) | Nivel: {p_niv} | Entrenador: {e_nom}")

        # Consulta 4: Promedio de nivel por entrenador
        imprimir_separador("CONSULTA 4: Promedio de Nivel por Entrenador")
        for entrenador_nom, promedio in queries.promedio_nivel_por_entrenador(session):
            print(f"- {entrenador_nom}: {promedio} pts de nivel promedio")

        # Consulta 5: Conteo de Pokémon por tipo
        imprimir_separador("CONSULTA 5: Cantidad de Pokémon por Tipo")
        for tipo_nom, cantidad in queries.conteo_pokemon_por_tipo(session):
            print(f"- Tipo {tipo_nom}: {cantidad} Pokémon")

        # Consulta 6: Estadísticas de batallas por entrenador
        imprimir_separador("CONSULTA 6: Estadísticas de Batallas")
        for nom, jugadas, vic, der in queries.estadisticas_batallas(session):
            # Calculamos empates de forma lógica para la visualización
            empates = jugadas - (vic + der)
            print(f"- {nom} -> Jugadas: {jugadas} | V: {vic} | D: {der} | E: {empates}")

        # Consulta 7: Región con mayor promedio de insignias
        imprimir_separador("CONSULTA 7: Región con Más Insignias Promedio")
        reg_nombre, reg_promedio = queries.region_mas_insignias(session)
        print(f"La región top es {reg_nombre} con un promedio de {reg_promedio}")

        # Consulta 8: Consulta libre con SQL crudo
        imprimir_separador("CONSULTA 8: Consulta Libre (Gimnasios Invictos)")
        gimnasios = queries.consulta_libre(session)
        for gim in gimnasios:
            print(f"- Ash Ketchum está invicto en: {gim['lugar_gimnasio']}")


if __name__ == "__main__":
    main()
