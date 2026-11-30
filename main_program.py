# PYTHON PROGRAM <ITB Jatinangor Hotspot Checker & Recommender>

# DECLARATIONS
# voltage_stability : boolean
# locations : an array of strings
# bandwidth : an array of floats
# users : array of int
# voltage_logs : 2D array of float
# current_building_index, distance : integer
# obstacle_type, signal_quality, bandwidth_status, recommender : string


# ALGORITHM
locations = ["Gedung Utama", "KOICA", "GKU3", "GKU1"]
bandwidths = [411.0, 340.0, 278.0, 260.0]

# Dummy Data
users = [100, 100, 60, 15]
voltage_logs = [[10.0, 12.5, 11.0, 13.0, 10.5],
                [11.0, 13.5, 11.5, 12.0, 10.0],
                [12.5, 11.5, 13.0, 10.5, 10.0],
                [14.0, 10.5, 12.5, 11.0, 13.0]]

def subprogram_01(distance, obstacle_type):
    # SUBPROGRAM 01 <Signal Quality Checker>

    # DECLARATIONS
    # factor, effective_range, signal_percentage : float

    # ALGORITHM
    # Identifyinf the obstacle's range factor
    factor = 0.0
    if obstacle_type == 1: # No Obstacle
        factor += 1.00
    elif obstacle_type == 2: # Window
        factor += 0.60
    elif obstacle_type == 3: # Wooden wall
        factor += 0.30
    elif obstacle_type == 4: # Interior Wall
        factor += 0.15
    else:
        factor += 0.10 # Other Obstacle

    # Calculations
    effective_range = 100.0 * factor
    signal_percentage = 100.0 - ((distance/effective_range) * 100.0)

    # Returning Signal Quality
    if signal_percentage >= 76.0:
        return "Excellent"
    elif 76.0 > signal_percentage >= 51.0:
        return "Good"
    elif 51.0 > signal_percentage >= 26.0:
        return "Fair"
    elif 26.0 > signal_percentage:
        return "Poor"
    else:
        return "Poor"

def subprogram_02(current_building_index):
    # SUBPROGRAM 02 <Bandwidth Checker>

    # DECLARATIONS
    # i, active_users : integer
    # total_bandwidth, speed_per_user : float

    # ALGORITHM
    i = current_building_index
    active_users = users[i]
    total_bandwidth = bandwidths[i]

    if active_users == 0:
        speed_per_user = total_bandwidth
    else:
        speed_per_user = total_bandwidth / active_users

    if speed_per_user >= 10.0:
        return "Normal"
    else:
        return "Congested"

def subprogram_03(current_building_index):
    # SUBPROGRAM 03 <Voltage Stability Checker>

    # DECLARATIONS
    # s, i : integer
    # voltage_log : array of float
    # Stable : boolean

    # ALGORITHM
    s = current_building_index
    voltage_log = voltage_logs[s]

    #Set initial values
    i = 0
    Stable = True

    #Check each voltage reading
    while i < len(voltage_log):
        if voltage_log[i] < 10.0:
            Stable = False
            return Stable
        else:
            i = i + 1

    return Stable

def subprogram_04(current_building_index):
    # SUBPROGRAM 04 <Access Point Recommender>

    # DECLARATIONS
    # i : integer
    # Found, Stable : boolean
    # Bandwidth_status : string

    # ALGORITHM
    i = 0

    while i < 4:
        if i == current_building_index:
            i = i + 1
        else:
            Stable = subprogram_03(i)
            Bandwidth_status = subprogram_02(i)
            if Stable == True and Bandwidth_status == "Normal":
                return f"We recommend moving to {locations[i]}"
            else:
                i = i + 1

    return "We're sorry, all nearby APs are currently unstable :("

# MAIN PROGRAM

print("-"*20 + "ITB Jatinangor Hotspot Checker & Recommender" + "-"*20)

print("\nWhich building are you currently in?\n1. Gedung Utama\n2. KOICA\n3. GKU3\n4. GKU1")
ask_location = int(input("Pick a number (1-4): "))

current_building_index = ask_location - 1

distance = int(input("\nHow far are you from the Access Point (in meters)? "))

print("\nWhat is the obstacle type?\n1. no obstacle\n2. window\n3. wooden wall\n4. interior wall\n5. other obstacle")
obstacle_type = int(input("Pick a number (1-5): "))

# Call Subprogram 01
signal_quality = subprogram_01(distance, obstacle_type)

# Call Subprogram 02
bandwidth_status = subprogram_02(current_building_index)

# Call Subprogram 03
voltage_stability = subprogram_03(current_building_index)

print(f"\nHere's the diagnostics result for your current position in {locations[current_building_index]}:")
print(f"The Signal Quality is {signal_quality}.") # Subprogram 01's result
print(f"The Bandwidth Status is {bandwidth_status}.") # Subprogram 02's result
if voltage_stability is True: # Subprogram 03's result
    print(f"The Voltage is Stable.")
else:
    print(f"The Voltage is Unstable.")


if (signal_quality == "Excellent" or signal_quality == "Good") and bandwidth_status == "Normal" and voltage_stability is True:
    print("\nYou can stay at your current position :)")
else:
    print("\nWe found an error :(")
    print("Checking nearby buildings...")

    # Call subprogram 04
    recommender = subprogram_04(current_building_index)
    print(recommender)