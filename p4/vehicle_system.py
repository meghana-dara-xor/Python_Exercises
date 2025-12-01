class Vehicle:
    def start(self):
        print("Vehicle started.")

    def stop(self):
        print("Vehicle stopped.")

class Car(Vehicle):
    def play_music(self):
        print("Playing music in the car.")

class ElectricMixin:
    def start(self):
        print("Performing battery check...")
        super().start()

class AutopilotMixin:
    def start(self):
        print("Calibrating sensors for autopilot...")
        super().start()

class Tesla(AutopilotMixin, ElectricMixin, Car):
    pass
    
if __name__ == "__main__":
    my_tesla = Tesla()

    print("\n--- Starting Tesla ---")
    my_tesla.start()

    print("\n--- Playing Music ---")
    my_tesla.play_music()

    print("\n--- Stopping Tesla ---")
    my_tesla.stop()
