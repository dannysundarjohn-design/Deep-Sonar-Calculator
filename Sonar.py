import math
import statistics
from datetime import datetime

def calculate_water_volume(area, depths):
    average_depth = statistics.mean(depths)
    volume = area * average_depth
    return average_depth, volume

print("=== WATER VOLUME CALCULATOR ===")

area = float(input("Enter surface area (m²): "))

depths = list(map(float, input(
    "Enter depth measurements (m), separated by spaces: "
).split()))

average_depth, volume = calculate_water_volume(area, depths)

print("\n--- RESULTS ---")
print("Surface Area:", area, "m²")
print("Average Depth:", round(average_depth, 2), "m")
print("Volume : ", volume, " m³")
print("Calculation Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))