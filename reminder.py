import time
from plyer import notification

while True:
    print("Time to drink water!")
    notification.notify(title = "Drink some water" , message = "Stay Hyderated Disha ")
    time.sleep(3600)  # Wait for 1 hour before reminding again



# import time

# while True:
#     print("Time to drink water!")
#     time.sleep(3600)  # Wait for 1 hour before reminding again

#we cannot get any notification by this above code , insted we need to install plyer 
# using pip install plyer
