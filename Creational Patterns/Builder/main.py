from builders import CarBuilder, CarManualBuilder
from director import Director


def main() -> None:
    director = Director()

    car_builder = CarBuilder()
    director.construct_sports_car(car_builder)
    car = car_builder.get_product()
    print(car)

    manual_builder = CarManualBuilder()
    director.construct_sports_car(manual_builder)
    manual = manual_builder.get_product()
    print(manual)

    director.construct_suv(car_builder)
    suv = car_builder.get_product()
    print(suv)


if __name__ == "__main__":
    main()