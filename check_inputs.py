import math
def convert_years_to_seconds(years):
    days = years * 365.25
    hours = days * 24
    minutes = hours * 60
    seconds = minutes * 60
    return seconds

def convert_distance_to_meters(distance_in_light_years):
    speed_of_light_mps = 3 * (10**8)
    seconds_in_one_year = convert_years_to_seconds(1)
    meters_in_one_light_year = speed_of_light_mps * seconds_in_one_year
    return distance_in_light_years * meters_in_one_light_year

def convert_acceleration(acceleration_gforce):
    return acceleration_gforce * 9.8
 
#Main Stuff

print("Welcome to the space travel calculator!")

print('What type of visit would you like to make?  "fly-by" or "stop"?')
visit_type = input().lower().strip()

if visit_type == "fly-by" or visit_type == "flyby":
    print("Great choice to do a fly-by visit!")
elif visit_type == "stop":
    print("Great choice to do a stop visit!")
else:
    print("Invalid visit type entered.")


print('What type of physics would you like to use?  "newtonian" or "relativistic"?')
physics_type = input().lower().strip()

if physics_type == "newtonian":
    print("You'll be using newtonian physics!")
elif physics_type == "relativistic":
    print("You'll be using relativistic physics!")
else:
    print("Invalid physics type entered.")


print("What is your desired acceleration?")
accel_input = input().lower().strip()


is_accel_valid = False


if accel_input.endswith('g'):
    number_part = accel_input[:-1]
    try:
        g_force = float(number_part)
        if g_force > 0:
            acceleration_mpss = convert_acceleration(g_force)
            print(f"Acceleration in meters per second squared is {acceleration_mpss}")
            is_accel_valid = True
    except ValueError:
        is_accel_valid = False

if is_accel_valid == False:
    print("Invalid acceleration entered.")

print("What is your desired destination?")
print("Please enter one of the following [Alpha Centauri, Vulcan, Polaris]")
print("or a distance in either meters or light years.")
dest_input = input().lower().strip()

is_dest_valid = False
distance_in_meters = 0.0

if dest_input == "alpha centauri":
    distance_in_meters = convert_distance_to_meters(4.37)
    is_dest_valid = True
elif dest_input == "vulcan":
    distance_in_meters = convert_distance_to_meters(16.5)
    is_dest_valid = True
elif dest_input == "polaris":
    distance_in_meters = convert_distance_to_meters(433)
    is_dest_valid = True
else:
    parts = dest_input.split()
    if len(parts) == 2:
        number_text = parts[0]
        unit_text = parts[1]
        try:
            value = float(number_text)
            if value > 0:
                if unit_text == "ly" or unit_text == "lightyear" or unit_text == "lightyears":
                    distance_in_meters = convert_distance_to_meters(value)
                    is_dest_valid = True
                elif unit_text == "m" or unit_text == "meter" or unit_text == "meters":
                    distance_in_meters = value
                    is_dest_valid = True
        except ValueError:
            is_dest_valid = False

if is_dest_valid == True:
    print(f"Distance to destination in meters is {distance_in_meters:g}")
else:
    print("Invalid destination entered.")