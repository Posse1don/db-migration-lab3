import csv
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import WeatherData

DATABASE_URI = 'postgresql://user:password@localhost:5433/weather_db'
engine = create_engine(DATABASE_URI)

Session = sessionmaker(bind=engine)
session = Session()

def load_weather_data(csv_file_path):
    
    with open(csv_file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            try:
                last_updated_dt = datetime.strptime(row['last_updated'], '%Y-%m-%d %H:%M')
            except ValueError:
                last_updated_dt = datetime.strptime(row['last_updated'], '%Y-%m-%d %H:%M:%S')

            weather_record = WeatherData(
                country=row['country'],
                wind_degree=int(row['wind_degree']),
                wind_kph=float(row['wind_kph']),
                moon_phase=row['moon_phase'],
                last_updated=last_updated_dt,
                sunrise=row['sunrise'],
                precip_mm=float(row['precip_mm']),
                precip_in=float(row['precip_in'])
            )
            session.add(weather_record)
        
        session.commit()
        print("done")

if __name__ == "__main__":
    load_weather_data('GlobalWeatherRepository.csv')