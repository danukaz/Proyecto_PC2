# seed.py
from database import engine
from models import (
    Batalla,
    Entrenador,
    Participacion,
    Pokemon,
    PokemonTipo,
    Region,
    Tipo,
)
from sqlmodel import SQLModel, Session


def seed_data(session: Session) -> None:
    """Pobla la base de datos con datos iniciales coherentes de forma idempotente."""

    # 1. ELIMINAR Y RECREAR TABLAS (Garantiza Idempotencia)
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)

    # ==========================================
    # 2. INSERTAR REGIONES (Mínimo 4 de distintas generaciones)
    # ==========================================
    kanto = Region(
        nombre="Kanto", generacion=1, descripcion="Región del este del mundo Pokémon."
    )
    johto = Region(nombre="Johto", generacion=2, descripcion="Vecina de Kanto.")
    hoenn = Region(nombre="Hoenn", generacion=3, descripcion="Región muy acuática.")
    sinnoh = Region(nombre="Sinnoh", generacion=4, descripcion="Región montañosa.")

    session.add_all([kanto, johto, hoenn, sinnoh])
    session.flush()  # Genera los IDs en la BD sin cerrar la transacción

    # ==========================================
    # 3. INSERTAR TIPOS (Mínimo 8, inc. Fuego, Agua, Eléctrico)
    # ==========================================
    fuego = Tipo(nombre="Fuego", color_hex="#F08030")
    agua = Tipo(nombre="Agua", color_hex="#6890F0")
    electrico = Tipo(nombre="Eléctrico", color_hex="#F8D030")
    planta = Tipo(nombre="Planta", color_hex="#78C850")
    hielo = Tipo(nombre="Hielo", color_hex="#98D8D8")
    lucha = Tipo(nombre="Lucha", color_hex="#C03028")
    veneno = Tipo(nombre="Veneno", color_hex="#A040A0")
    volador = Tipo(nombre="Volador", color_hex="#A890F0")

    session.add_all([fuego, agua, electrico, planta, hielo, lucha, veneno, volador])
    session.flush()

    # ==========================================
    # 4. INSERTAR ENTRENADORES (Mínimo 8, 2 campeones, 2 en la misma región)
    # ==========================================
    ash = Entrenador(
        nombre="Ash Ketchum", edad=10, insignias=8, es_campeon=True, region_id=kanto.id
    )
    gary = Entrenador(
        nombre="Gary Oak", edad=11, insignias=8, es_campeon=False, region_id=kanto.id
    )
    misty = Entrenador(
        nombre="Misty", edad=12, insignias=4, es_campeon=False, region_id=kanto.id
    )
    brock = Entrenador(
        nombre="Brock", edad=15, insignias=3, es_campeon=False, region_id=kanto.id
    )

    ethan = Entrenador(
        nombre="Ethan", edad=12, insignias=8, es_campeon=True, region_id=johto.id
    )
    lyra = Entrenador(
        nombre="Lyra", edad=12, insignias=7, es_campeon=False, region_id=johto.id
    )

    brendan = Entrenador(
        nombre="Brendan", edad=12, insignias=6, es_campeon=False, region_id=hoenn.id
    )
    lucas = Entrenador(
        nombre="Lucas", edad=13, insignias=5, es_campeon=False, region_id=sinnoh.id
    )

    session.add_all([ash, gary, misty, brock, ethan, lyra, brendan, lucas])
    session.flush()

    # ==========================================
    # 5. INSERTAR POKÉMON (Mínimo 20, 3 shiny, 2 con apodo, niveles >80 y <20)
    # ==========================================
    pokemons = [
        # Pokémon de Ash
        Pokemon(
            nombre="Pikachu",
            nivel=88,
            puntos_vida=200,
            es_shiny=False,
            apodo="Compañero",
            entrenador_id=ash.id,
        ),
        Pokemon(
            nombre="Charizard",
            nivel=85,
            puntos_vida=250,
            es_shiny=False,
            entrenador_id=ash.id,
        ),
        Pokemon(
            nombre="Caterpie",
            nivel=5,
            puntos_vida=20,
            es_shiny=True,
            entrenador_id=ash.id,
        ),  # Shiny 1 y Nivel <20
        # Pokémon de Gary
        Pokemon(
            nombre="Blastoise",
            nivel=82,
            puntos_vida=260,
            es_shiny=False,
            entrenador_id=gary.id,
        ),
        Pokemon(
            nombre="Umbreon",
            nivel=75,
            puntos_vida=210,
            es_shiny=False,
            entrenador_id=gary.id,
        ),
        # Pokémon de Misty
        Pokemon(
            nombre="Starmie",
            nivel=35,
            puntos_vida=110,
            es_shiny=False,
            entrenador_id=misty.id,
        ),
        Pokemon(
            nombre="Psyduck",
            nivel=22,
            puntos_vida=90,
            es_shiny=False,
            apodo="DolorCabeza",
            entrenador_id=misty.id,
        ),  # Apodo 2
        # Pokémon de Brock
        Pokemon(
            nombre="Onix",
            nivel=30,
            puntos_vida=140,
            es_shiny=False,
            entrenador_id=brock.id,
        ),
        Pokemon(
            nombre="Geodude",
            nivel=15,
            puntos_vida=60,
            es_shiny=False,
            entrenador_id=brock.id,
        ),  # Nivel <20
        # Pokémon de Ethan
        Pokemon(
            nombre="Typhlosion",
            nivel=83,
            puntos_vida=245,
            es_shiny=False,
            entrenador_id=ethan.id,
        ),
        Pokemon(
            nombre="Red Gyarados",
            nivel=50,
            puntos_vida=190,
            es_shiny=True,
            entrenador_id=ethan.id,
        ),  # Shiny 2
        # Pokémon de Lyra
        Pokemon(
            nombre="Meganium",
            nivel=45,
            puntos_vida=180,
            es_shiny=False,
            entrenador_id=lyra.id,
        ),
        Pokemon(
            nombre="Marill",
            nivel=12,
            puntos_vida=50,
            es_shiny=False,
            entrenador_id=lyra.id,
        ),  # Nivel <20
        # Pokémon de Brendan
        Pokemon(
            nombre="Sceptile",
            nivel=60,
            puntos_vida=210,
            es_shiny=False,
            entrenador_id=brendan.id,
        ),
        Pokemon(
            nombre="Swellow",
            nivel=42,
            puntos_vida=130,
            es_shiny=False,
            entrenador_id=brendan.id,
        ),
        Pokemon(
            nombre="Rayquaza",
            nivel=70,
            puntos_vida=300,
            es_shiny=True,
            entrenador_id=brendan.id,
        ),  # Shiny 3
        # Pokémon de Lucas
        Pokemon(
            nombre="Torterra",
            nivel=55,
            puntos_vida=220,
            es_shiny=False,
            entrenador_id=lucas.id,
        ),
        Pokemon(
            nombre="Staraptor",
            nivel=48,
            puntos_vida=140,
            es_shiny=False,
            entrenador_id=lucas.id,
        ),
        Pokemon(
            nombre="Bidoof",
            nivel=8,
            puntos_vida=40,
            es_shiny=False,
            entrenador_id=lucas.id,
        ),  # Nivel <20
        Pokemon(
            nombre="Lucario",
            nivel=65,
            puntos_vida=180,
            es_shiny=False,
            entrenador_id=lucas.id,
        ),
        Pokemon(
            nombre="Rayquaza",
            nivel=70,
            puntos_vida=300,
            es_shiny=True,
            apodo="Cielo",
            entrenador_id=brendan.id,
        ), #Shiny y con apodo
    ]

    session.add_all(pokemons)
    session.flush()

    # ==========================================
    # 6. ASIGNACIÓN DE TIPOS (Mínimo 6 Pokémon con 2 tipos)
    # ==========================================
    # Accedemos usando índices basados en el orden de inserción de arriba
    asociaciones_tipo = [
        PokemonTipo(pokemon_id=pokemons[0].id, tipo_id=electrico.id),  # Pikachu
        PokemonTipo(pokemon_id=pokemons[1].id, tipo_id=fuego.id),  # Charizard (Doble)
        PokemonTipo(pokemon_id=pokemons[1].id, tipo_id=volador.id),
        PokemonTipo(
            pokemon_id=pokemons[2].id, tipo_id=planta.id
        ),  # Caterpie (Simulado)
        PokemonTipo(pokemon_id=pokemons[3].id, tipo_id=agua.id),  # Blastoise
        PokemonTipo(pokemon_id=pokemons[5].id, tipo_id=agua.id),  # Starmie (Doble)
        PokemonTipo(pokemon_id=pokemons[5].id, tipo_id=hielo.id),
        PokemonTipo(pokemon_id=pokemons[6].id, tipo_id=agua.id),  # Psyduck
        PokemonTipo(pokemon_id=pokemons[7].id, tipo_id=lucha.id),  # Onix (Doble)
        PokemonTipo(pokemon_id=pokemons[7].id, tipo_id=veneno.id),
        PokemonTipo(pokemon_id=pokemons[8].id, tipo_id=lucha.id),  # Geodude
        PokemonTipo(pokemon_id=pokemons[9].id, tipo_id=fuego.id),  # Typhlosion
        PokemonTipo(pokemon_id=pokemons[10].id, tipo_id=agua.id),  # Gyarados (Doble)
        PokemonTipo(pokemon_id=pokemons[10].id, tipo_id=volador.id),
        PokemonTipo(pokemon_id=pokemons[11].id, tipo_id=planta.id),  # Meganium
        PokemonTipo(pokemon_id=pokemons[12].id, tipo_id=agua.id),  # Marill
        PokemonTipo(pokemon_id=pokemons[13].id, tipo_id=planta.id),  # Sceptile
        PokemonTipo(pokemon_id=pokemons[14].id, tipo_id=volador.id),  # Swellow
        PokemonTipo(pokemon_id=pokemons[15].id, tipo_id=volador.id),  # Rayquaza
        PokemonTipo(pokemon_id=pokemons[16].id, tipo_id=planta.id),  # Torterra (Doble)
        PokemonTipo(pokemon_id=pokemons[16].id, tipo_id=volador.id),
        PokemonTipo(pokemon_id=pokemons[17].id, tipo_id=volador.id),  # Staraptor
        PokemonTipo(pokemon_id=pokemons[18].id, tipo_id=planta.id),  # Bidoof
        PokemonTipo(pokemon_id=pokemons[19].id, tipo_id=lucha.id),  # Lucario (Doble)
        PokemonTipo(pokemon_id=pokemons[19].id, tipo_id=veneno.id),
    ]

    session.add_all(asociaciones_tipo)
    session.flush()

    # ==========================================
    # 7. INSERTAR BATALLAS Y PARTICIPACIONES (Mínimo 6, 1 empate coherente)
    # ==========================================
    b1 = Batalla(
        fecha="2026-05-01", lugar="Gimnasio Celeste", rondas=3, ganador_id=ash.id
    )
    b2 = Batalla(
        fecha="2026-05-05", lugar="Gimnasio Plateado", rondas=4, ganador_id=gary.id
    )
    b3 = Batalla(fecha="2026-05-10", lugar="Meseta Añil", rondas=5, ganador_id=ash.id)
    b4 = Batalla(fecha="2026-05-15", lugar="Liga Johto", rondas=3, ganador_id=ethan.id)
    b5 = Batalla(
        fecha="2026-05-20", lugar="Frente de Batalla", rondas=2, ganador_id=brendan.id
    )
    b6 = Batalla(
        fecha="2026-05-25", lugar="Pueblo Paleta", rondas=6, ganador_id=None
    )  # Empate

    session.add_all([b1, b2, b3, b4, b5, b6])
    session.flush()

    participaciones = [
        # Batalla 1: Ash gana, Misty pierde
        Participacion(batalla_id=b1.id, entrenador_id=ash.id, resultado="victoria"),
        Participacion(batalla_id=b1.id, entrenador_id=misty.id, resultado="derrota"),
        # Batalla 2: Gary gana, Brock pierde
        Participacion(batalla_id=b2.id, entrenador_id=gary.id, resultado="victoria"),
        Participacion(batalla_id=b2.id, entrenador_id=brock.id, resultado="derrota"),
        # Batalla 3: Ash gana, Gary pierde
        Participacion(batalla_id=b3.id, entrenador_id=ash.id, resultado="victoria"),
        Participacion(batalla_id=b3.id, entrenador_id=gary.id, resultado="derrota"),
        # Batalla 4: Ethan gana, Lyra pierde
        Participacion(batalla_id=b4.id, entrenador_id=ethan.id, resultado="victoria"),
        Participacion(batalla_id=b4.id, entrenador_id=lyra.id, resultado="derrota"),
        # Batalla 5: Brendan gana, Lucas pierde
        Participacion(batalla_id=b5.id, entrenador_id=brendan.id, resultado="victoria"),
        Participacion(batalla_id=b5.id, entrenador_id=lucas.id, resultado="derrota"),
        # Batalla 6: Ash y Gary empatan
        Participacion(batalla_id=b6.id, entrenador_id=ash.id, resultado="empate"),
        Participacion(batalla_id=b6.id, entrenador_id=gary.id, resultado="empate"),
    ]

    session.add_all(participaciones)
    session.commit()
