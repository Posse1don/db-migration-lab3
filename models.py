from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class WeatherData(Base):
    __tablename__ = 'weather_data'

    id = Column(Integer, primary_key=True, autoincrement=True)
    country = Column(String(255))
    wind_degree = Column(Integer)
    wind_kph = Column(Float)
    moon_phase = Column(String(50))
    last_updated = Column(DateTime)
    sunrise = Column(String(20))
    precip_mm = Column(Float)
    precip_in = Column(Float)