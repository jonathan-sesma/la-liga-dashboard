from sqlalchemy.orm import Session
from app.models import Season

def get_season_by_year(
        db: Session,
        season_year: int,
) -> Season | None:
    return db.query(Season).filter(
        Season.year == season_year
    ).first()

def get_or_create_season(
        db: Session, 
        season_year: int
) -> Season:
    season_obj = (
        db.query(Season)
        .filter(Season.year == season_year)
        .first()
    )

    if season_obj is None:
        season_obj = Season(
            year=season_year,
            label=str(season_year)
        )
        db.add(season_obj)
        db.flush()

    return season_obj