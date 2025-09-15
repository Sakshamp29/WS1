import numpy as np

# File paths
sensor_data_path = 'sensor_data.csv'      # Change to actual file path
robot_path_path = 'robot_path.csv'        # Change to actual file path
sensor_output_path = 'sensor_data_processed.csv'
robot_output_path = 'robot_path_analysis.csv'


### === Project 1: Sensor Data Processing ===

# Load sensor data (assume header present)
sensor_data = np.genfromtxt(sensor_data_path, delimiter=',', skip_header=1)

# Assuming columns: Time | Temperature | Distance | Battery
time = sensor_data[:, 0]
temperature = sensor_data[:, 1]
distance = sensor_data[:, 2]
battery = sensor_data[:, 3]

# Calculate average, min, max
temp_avg = np.mean(temperature)
temp_min = np.min(temperature)
temp_max = np.max(temperature)

dist_avg = np.mean(distance)
dist_min = np.min(distance)
dist_max = np.max(distance)

battery_avg = np.mean(battery)
battery_min = np.min(battery)
battery_max = np.max(battery)

# Time when temperature was highest
max_temp_idx = np.argmax(temperature)
time_max_temp = time[max_temp_idx]

# Count how many times battery < 30%
battery_below_30_count = np.sum(battery < 30)

# Save results
with open(sensor_output_path, 'w') as f:
    f.write('Statistic,Temperature,Distance,Battery,Max_Temp_Time,Battery_Below_30_Count\n')
    f.write(f'Average,{temp_avg},{dist_avg},{battery_avg},{time_max_temp},{battery_below_30_count}\n')
    f.write(f'Minimum,{temp_min},{dist_min},{battery_min},,\n')
    f.write(f'Maximum,{temp_max},{dist_max},{battery_max},,\n')


### === Project 2: Robot Path Analysis ===

# Load robot positions (assume header present)
robot_data = np.genfromtxt(robot_path_path, delimiter=',', skip_header=1)

# Assuming columns: X, Y
positions = robot_data[:, :2]

# 1. Total distance traveled
stepwise_distances = np.linalg.norm(np.diff(positions, axis=0), axis=1)
total_distance = np.sum(stepwise_distances)

# 2. Farthest point from origin (0,0)
distances_from_origin = np.linalg.norm(positions, axis=1)
max_dist_idx = np.argmax(distances_from_origin)
farthest_point = positions[max_dist_idx]

# 3. Revisited positions?
unique_positions = np.unique(positions, axis=0)
revisited = len(unique_positions) != len(positions)

# Save results
with open(robot_output_path, 'w') as f:
    f.write('Total_Distance_Travelled,Farthest_Point_X,Farthest_Point_Y,Revisited_Position\n')
    f.write(f'{total_distance},{farthest_point[0]},{farthest_point[1]},{revisited}\n')


print("Processing completed. Output files:")
print(f" - {sensor_output_path}")
print(f" - {robot_output_path}")
