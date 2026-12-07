"""
1.  Answer the following questions
a. What is duck typing, as explained in the video?

Duck typing is a way of achieving polymorphism in Python where an object can be used based on the methods and attributes it has, rather than its class or type.

b. What did the Car class need to have so it could work inside the same loop as Dog and Cat, even if it does not inherit from the Animal class?

The Car class needed to have a speak() method, just like Dog and Cat, so it could be called inside the same loop.
"""

class Car:
    def move(self):
        print("The car drives on the road.")

class Boat:
    def move(self):
        print("The boat sails on water.")

class Drone:
    def move(self):
        print("The drone flies in the sky.")

def start_trip(vehicle):
    vehicle.move()

car = Car()
boat = Boat()
drone = Drone()

start_trip(car)
start_trip(boat)
start_trip(drone)

"""
3. How does the code in 2.2 demonstrate polymorphism?
The code demonstrates polymorphism because the same start_trip() function can work with different objects. Each object has its own move() method, which produces a different output depending on the vehicle. This is an example of duck typing because the classes do not need to inherit from the same parent class as long as they have the required method."""