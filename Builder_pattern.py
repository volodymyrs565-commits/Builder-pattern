class Car:
    def __init__(self):
        self.seats = None
        self.engine = None
        self.tripComputer = None
        self.gps = None


class Manual:
    def __init__(self):
        self.seats = None
        self.engine = None
        self.tripComputer = None
        self.gps = None


class Builder:
    def reset(self):
        pass

    def setSeats(self, number):
        pass

    def setEngine(self, engine):
        pass

    def setTripComputer(self):
        pass

    def setGPS(self):
        pass


class CarBuilder(Builder):
    def reset(self):
        self.car = Car()

    def setSeats(self, number):
        self.car.seats = number

    def setEngine(self, engine):
        self.car.engine = engine

    def setTripComputer(self):
        self.car.tripComputer = True

    def setGPS(self):
        self.car.gps = True

    def getResult(self):
        return self.car


class CarManualBuilder(Builder):
    def reset(self):
        self.manual = Manual()

    def setSeats(self, number):
        self.manual.seats = number

    def setEngine(self, engine):
        self.manual.engine = engine

    def setTripComputer(self):
        self.manual.tripComputer = True

    def setGPS(self):
        self.manual.gps = True

    def getResult(self):
        return self.manual


class Director:
    def makeSportsCar(self, builder):
        builder.reset()
        builder.setSeats(2)
        builder.setEngine("SportEngine")
        builder.setTripComputer()
        builder.setGPS()

    def makeSUV(self, builder):
        builder.reset()
        builder.setSeats(5)
        builder.setEngine("SUVEngine")
        builder.setGPS()


class Client:
    def run(self):
        director = Director()

        carBuilder = CarBuilder()
        director.makeSportsCar(carBuilder)
        car = carBuilder.getResult()

        manualBuilder = CarManualBuilder()
        director.makeSportsCar(manualBuilder)
        manual = manualBuilder.getResult()

        print(vars(car))
        print(vars(manual))


Client().run()


