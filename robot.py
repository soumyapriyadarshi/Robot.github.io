import time
# Creating a Robot Class
class Robot:
    def __init__(self, name, battery):
        self.name = name
        self.battery = battery
        self.motorRunning = False
        self.leftMotor = False
        self.RightMotor = False
        print(self.name)
        print(self.battery)
    
    #Robot Start.....
    def start(self):
        self.motorRunning = True
        print("Robot Starting....")

    # Robot Moving forward
    def moveForward(self):
        self.motorRunning = True
        self.leftMotor = True
        self.RightMotor = True
        print("Rbobt moving Forward")
    
    #Roobot move Left
    def left_turn(self):
        self.RightMotor = True
        self.leftMotor = False
        print("Robot Turn Left succussefully...")
    
    #Roobot move right
    def right_turn(self):
        self.RightMotor = False
        self.leftMotor = True
        print("Robot Turn Right succussefully...")

# Creating A Robot Object and starting the robot
robo1 = Robot("Akira", 100)
robo1.start()

# List of object detected at different distances in meter....
left_obj_dis = [1, 4, 8, 10, 20, 30]
right_obj_dis = [2, 5, 7, 9, 15, 25]

# Condition for moving left
for distace in right_obj_dis:
    if distace <= 5:
        print(f"Object detected..., Distance = {distace} m")
        print("object is in right Side, Moving left")
        robo1.left_turn()
        time.sleep(1)
else:
    print("No Object Detected.....")
    robo1.moveForward()
    time.sleep(3)

# Condition for moving Right
for distace in left_obj_dis:
    if distace <= 5:
        print(f"object detected....., Distace = {distace} m")
        print("object is in left Side, Moving right")
        robo1.right_turn()
        time.sleep(1)
else:
    print("No Object Detected..")
    robo1.moveForward()
    time.sleep(3)