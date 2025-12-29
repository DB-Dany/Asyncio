from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String


# Базовый класс для моделей
class Base(DeclarativeBase):
    pass


# Модель персонажа Star Wars
class Person(Base):
    __tablename__ = "people"

    # ID персонажа из SWAPI
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Имя персонажа
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    birth_year: Mapped[str] = mapped_column(String(32))
    eye_color: Mapped[str] = mapped_column(String(64))
    gender: Mapped[str] = mapped_column(String(32))
    hair_color: Mapped[str] = mapped_column(String(64))
    homeworld: Mapped[str] = mapped_column(String(255))
    mass: Mapped[str] = mapped_column(String(32))
    skin_color: Mapped[str] = mapped_column(String(64))
