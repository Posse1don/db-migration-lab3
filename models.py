from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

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
    precipitations = relationship("Precipitation", back_populates="weather")

class Precipitation(Base):
    __tablename__ = 'precipitations'
    id = Column(Integer, primary_key=True, autoincrement=True)
    weather_data_id = Column(Integer, ForeignKey('weather_data.id'), nullable=False)
    precip_mm = Column(Float)
    precip_in = Column(Float)
    should_go_out = Column(Boolean)
    weather = relationship("WeatherData", back_populates="precipitations")