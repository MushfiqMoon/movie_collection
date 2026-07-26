from database import Base
from sqlalchemy import Column, Integer, String, Float


class Movies(Base):
    __tablename__ = "movies"

    movie_id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    director = Column(String, nullable=False)
    genre = Column(String, nullable=False)
    duration = Column(Integer, nullable=False)
    rating = Column(Float, nullable=False)
