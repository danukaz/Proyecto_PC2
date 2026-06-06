from sqlmodel import Session, func, select, text
from models import Entrenador, Participacion, Pokemon, Region, Tipo

### Consultas con filtros


def pokemon_alto_nivel(session: Session, umbral: int = 70) -> list[Pokemon]:
    """Retorna los Pokemon con nivel mayor al umbral especificado en orden descendente"""
    statement = (
        select(Pokemon).where(Pokemon.nivel >= umbral).order_by(Pokemon.nivel.desc())
    )
    return list(session.exec(statement).all())


def campeones_por_region(session: Session, nombre_region: str) -> list[Entrenador]:
    """Retorna los entrenadores campeones de una región específica"""
    statement = (
        select(Entrenador)
        .join(Region)
        .where(Region.nombre == nombre_region)
        .where(Entrenador.es_campeon == True)  # noqa: E712
    )
    return list(session.exec(statement).all())


def shiny_con_apodo(session: Session) -> list[tuple[str, str, int, str]]:
    """Retorna datos de Pokemon shiny con apodo junto al nombre de su entrenador"""
    statement = (
        select(Pokemon.nombre, Pokemon.apodo, Pokemon.nivel, Entrenador.nombre)
        .join(Entrenador)
        .where(Pokemon.es_shiny == True)  # noqa: E712
        .where(Pokemon.apodo != None)  # noqa: E711
    )
    return [tuple(row) for row in session.exec(statement).all()]  # type: ignore


### Consultas con agregaciones


def promedio_nivel_por_entrenador(session: Session) -> list[tuple[str, float]]:
    """Retorna el nombre de cada entrenador y el promedio de nivel de sus Pokemon."""
    statement = (
        select(
            Entrenador.nombre,
            func.round(func.avg(Pokemon.nivel), 2),
        )
        .join(Pokemon)
        .group_by(Entrenador.id, Entrenador.nombre)
        .order_by(func.avg(Pokemon.nivel).desc())
    )
    return [tuple(row) for row in session.exec(statement).all()]  # type: ignore


def conteo_pokemon_por_tipo(session: Session) -> list[tuple[str, int]]:
    """Retorna el nombre de cada tipo elemental y su cantidad de Pokemon asociados."""
    statement = (
        select(Tipo.nombre, func.count(Pokemon.id))
        .join(Tipo.pokemons)
        .group_by(Tipo.id, Tipo.nombre)
        .order_by(func.count(Pokemon.id).desc())
    )
    return [tuple(row) for row in session.exec(statement).all()]  # type: ignore


def estadisticas_batallas(session: Session) -> list[tuple[str, int, int, int]]:
    """Retorna el nombre del entrenador, batallas jugadas, victorias y derrotas."""
    statement = (
        select(
            Entrenador.nombre,
            func.count(Participacion.batalla_id),
            func.sum(text("CASE WHEN resultado = 'victoria' THEN 1 ELSE 0 END")),
            func.sum(text("CASE WHEN resultado = 'derrota' THEN 1 ELSE 0 END")),
        )
        .join(Participacion)
        .group_by(Entrenador.id, Entrenador.nombre)
        .order_by(func.count(Participacion.batalla_id).desc())
    )
    return [tuple(row) for row in session.exec(statement).all()]  # type: ignore


def region_mas_insignias(session: Session) -> tuple[str, float]:
    """Retorna la region con mayor promedio de insignias entre sus entrenadores."""
    statement = (
        select(Region.nombre, func.round(func.avg(Entrenador.insignias), 2))
        .join(Entrenador)
        .group_by(Region.id, Region.nombre)
        .order_by(func.avg(Entrenador.insignias).desc(), Region.nombre.asc())
        .limit(1)
    )
    result = session.exec(statement).first()
    return tuple(result) if result else ("", 0.0)  # type: ignore


### Consulta libre con SQL Crudo


def consulta_libre(session: Session) -> list[dict]:
    """Retorna los gimnasios/lugares invictos donde Ash Ketchum ha ganado todas sus batallas.

    Esta consulta utiliza una subconsulta correlacionada con NOT EXISTS para
    encontrar los lugares de batalla donde Ash ha participado pero NUNCA ha
    obtenido un resultado diferente de 'victoria' (es decir, invicto en ese lugar).
    """
    query_text = text(
        """
        SELECT DISTINCT b.lugar AS lugar_gimnasio
        FROM batalla b
        JOIN participacion p ON b.id = p.batalla_id
        JOIN entrenador e ON p.entrenador_id = e.id
        WHERE e.nombre = 'Ash Ketchum' AND p.resultado = 'victoria'
          AND NOT EXISTS (
              SELECT 1 
              FROM batalla b2
              JOIN participacion p2 ON b2.id = p2.batalla_id
              JOIN entrenador e2 ON p2.entrenador_id = e2.id
              WHERE e2.nombre = 'Ash Ketchum' 
                AND b2.lugar = b.lugar 
                AND p2.resultado != 'victoria'
          );
    """
    )
    result = session.exec(query_text)
    return [dict(row._mapping) for row in result]
