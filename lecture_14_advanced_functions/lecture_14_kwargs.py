def capitals(**kwargs):
    for key, value in kwargs.items():
        print(value, "is the capital of", key)


capitals(Canada="Ottawa", Ukraine="Kyiv", China="Beijing", USA="Washington")


def func(positional_args, default, *args, **kwargs):
    pass


def locate(place, planet="Earth"):
    print(place, "on", planet)

locate("Berlin")
locate("Breakfast", "Pluto")
locate("Craters", planet="Mercury")
