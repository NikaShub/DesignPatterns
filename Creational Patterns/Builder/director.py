from builder import Builder


class Director:
    def construct_sports_car(self, builder: Builder) -> None:
        builder.reset()
        builder.set_seats(2)
        builder.set_engine("V8 Sport Engine")
        builder.set_gps(True)

    def construct_suv(self, builder: Builder) -> None:
        builder.reset()
        builder.set_seats(7)
        builder.set_engine("V6 SUV Engine")
        builder.set_gps(True)