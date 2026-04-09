from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from models import WeatherData, Precipitation

DATABASE_URI = 'mysql+pymysql://user:password@localhost:3307/weather_db'
engine = create_engine(DATABASE_URI)
Session = sessionmaker(bind=engine)
session = Session()

def main():    
    while True:
        country = input("\nВведіть назву країни (англійською, наприклад Ukraine) або 'exit' для виходу: ").strip()
        
        if country.lower() == 'exit':
            print("Exit")
            break
            
        date_str = input("Введіть дату у форматі YYYY-MM-DD: ").strip()

        try:
            results = session.query(WeatherData, Precipitation)\
                .join(Precipitation, WeatherData.id == Precipitation.weather_data_id)\
                .filter(WeatherData.country.ilike(f"%{country}%"))\
                .filter(func.date(WeatherData.last_updated) == date_str)\
                .all()

            if not results:
                print(f"\nДаних для країни '{country}' на дату '{date_str}' не знайдено.")
                continue

            for weather, precip in results:
                print(f"\nПогода: {weather.country}")
                print(f"Дані оновлено: {weather.last_updated}")
                print(f"Фаза місяця: {weather.moon_phase}")
                print(f"Схід сонця: {weather.sunrise}")
                print(f"Вітер: {weather.wind_kph} км/год, напрямок {weather.wind_degree}°")
                print(f"Опади: {precip.precip_mm} мм ({precip.precip_in} дюймів)")
                print("-" * 30)

                if precip.should_go_out:
                    print("Опадів немає або вони мінімальні. Можна сміливо виходити на вулицю")
                else:
                    print("Обережно, присутні опади (> 0.5 мм). Краще залишитися вдома або взяти парасольку")

        except Exception as e:
            print(f"Error: {e}")

if __name__ == '__main__':
    main()