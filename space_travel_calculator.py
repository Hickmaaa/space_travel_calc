import math

def convert_years_to_seconds(years):
    days = years * 365.25
    hours = days * 24
    minutes = hours * 60
    seconds = minutes * 60
    return seconds

def convert_seconds_to_years(seconds):
    return seconds / (365.25 * 24 * 60 * 60)

def convert_distance_to_meters(distance_in_light_years):
    speed_of_light_mps = 3 * (10**8)
    seconds_in_one_year = convert_years_to_seconds(1)
    meters_in_one_light_year = speed_of_light_mps * seconds_in_one_year
    return distance_in_light_years * meters_in_one_light_year

def convert_acceleration(acceleration_gforce):
    return acceleration_gforce * 9.8

def calculate_newtonian_time_flyby(acceleration, distance):
    return math.sqrt((2 * distance) / acceleration)

def calculate_newtonian_time_visit(acceleration, distance):
    return math.sqrt((4 * distance) / acceleration)

def calculate_relativistic_time_flyby(acceleration, distance):
    c = 3 * (10**8)
    a = acceleration
    d = distance
    time_traveler = (c / a) * math.acosh((d * a / (c**2)) + 1)
    time_observer = math.sqrt((d / c)**2 + (2 * d / a))
    return time_traveler, time_observer

def calculate_relativistic_time_visit(acceleration, distance):
    c = 3 * (10**8)
    a = acceleration
    d = distance
    time_traveler = (2 * c / a) * math.acosh((d * a / (2 * c**2)) + 1)
    time_observer = math.sqrt((d / c)**2 + (4 * d / a))
    return time_traveler, time_observer

# Main Stuff

def run_calculator():
    
    print("Welcome to the space travel calculator!")

    visit_type = "fly-by"
    physics_type = "newtonian"
    acceleration_mpss = convert_acceleration(1.0)
    distance_in_meters = convert_distance_to_meters(4.37)

 
    print('What type of visit would you like to make?  "fly-by" or "stop"?')
    visit_type_input = input().lower().strip()
    if visit_type_input in ["fly-by", "flyby", "stop"]:
        visit_type = visit_type_input
        if visit_type == "flyby":
            visit_type = "fly-by"
        print(f"Great choice to do a {visit_type} visit!")
    else:
        print("Invalid visit type entered.")

  
    print('What type of physics would you like to use?  "newtonian" or "relativistic"?')
    physics_type_input = input().lower().strip()
    if physics_type_input in ["newtonian", "relativistic"]:
        physics_type = physics_type_input
        print(f"You'll be using {physics_type} physics!")
    else:
        print("Invalid physics type entered.")

    print("What is your desired acceleration?")
    accel_input = input().lower().strip()
    if accel_input.endswith('g'):
        try:
            g_force = float(accel_input[:-1])
            if g_force > 0:
                acceleration_mpss = convert_acceleration(g_force)
                print(f"Acceleration in meters per second squared is {acceleration_mpss}")
        except ValueError:
            print("Invalid acceleration entered.")
    else:
        print("Invalid acceleration entered.")


    print("What is your desired destination?")
    print("Please enter one of the following [Alpha Centauri, Vulcan, Polaris]")
    print("or a distance in either meters or light years.")
    dest_input = input().lower().strip()
    dest_valid = False

    if dest_input in ["alpha centauri", "vulcan", "polaris"]:
        dest_valid = True
        if dest_input == "alpha centauri":
            distance_in_meters = convert_distance_to_meters(4.37)
        elif dest_input == "vulcan":
            distance_in_meters = convert_distance_to_meters(16.5)
        elif dest_input == "polaris":
            distance_in_meters = convert_distance_to_meters(433)
    else:
        parts = dest_input.split()
        if len(parts) == 2:
            try:
                value = float(parts[0])
                unit = parts[1]
                if value > 0:
                    if unit in ["ly", "lightyear", "lightyears"]:
                        distance_in_meters = convert_distance_to_meters(value)
                        dest_valid = True
                    elif unit in ["m", "meter", "meters"]:
                        distance_in_meters = value
                        dest_valid = True
            except ValueError:
                pass 

    if dest_valid:
        print(f"Distance to destination in meters is {distance_in_meters:g}")
    else:
        print("Invalid destination entered.")


    if physics_type == "newtonian":
        if visit_type == "fly-by":
            time_sec = calculate_newtonian_time_flyby(acceleration_mpss, distance_in_meters)
        else:
            time_sec = calculate_newtonian_time_visit(acceleration_mpss, distance_in_meters)
        time_years = convert_seconds_to_years(time_sec)
        
        print(f"Newtonian physics {visit_type} travel time {time_years:.2f} years")

    elif physics_type == "relativistic":
        if visit_type == "fly-by":
            traveler_sec, observer_sec = calculate_relativistic_time_flyby(acceleration_mpss, distance_in_meters)
        else: 
            traveler_sec, observer_sec = calculate_relativistic_time_visit(acceleration_mpss, distance_in_meters)
        
        traveler_yrs = convert_seconds_to_years(traveler_sec)
        observer_yrs = convert_seconds_to_years(observer_sec)
        
        print(f"Relativistic physics {visit_type} traveler perceived time {traveler_yrs:.2f} years")
        print(f"Relativistic physics {visit_type} observer perceived time {observer_yrs:.2f} years")

# Call everythinggggggg
run_calculator()