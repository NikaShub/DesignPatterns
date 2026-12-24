from creators import RoadLogistics, SeaLogistics, AirLogistics


def main() -> None:
    road = RoadLogistics()
    road.plan_delivery("Electronics")

    sea = SeaLogistics()
    sea.plan_delivery("Cars")

    air = AirLogistics()
    air.plan_delivery("Medicine")


if __name__ == "__main__":
    main()