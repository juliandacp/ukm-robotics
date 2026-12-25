import time
import math
import random
from pymavlink import mavutil
from math import radians, cos, sin, asin, sqrt

# ==================== KONFIGURASI ====================
connection_string = 'tcp:localhost:5763'
vehicle = mavutil.mavlink_connection(connection_string)

# Home Location (FIXED - DO NOT CHANGE)
HOME_LAT = -7.61820826131198
HOME_LON = 112.845983505249
FLY_ALTITUDE = 100.0  # Meter
RADIUS = 750  # Meter

# ==================== MATH HELPER ====================
def haversine(lon1, lat1, lon2, lat2):
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    r = 6371  # Earth radius in km
    return c * r * 1000

def get_distance_metres(lat1, lon1, lat2, lon2):
    return haversine(lon1, lat1, lon2, lat2)

def generate_random_waypoint(center_lat, center_lon, radius_m):
    """
    Generate random GPS coordinate within radius from center point
    Returns (lat, lon) 
    """
    d = radius_m * math.sqrt(random.random())
    bearing = random.uniform(0, 2 * math.pi)
    dlat = d * math.cos(bearing) / 111320
    dlon = d * math.sin(bearing) / (111320 * math.cos(math.radians(center_lat)))
    return center_lat + dlat, center_lon + dlon

# ==================== MAVLINK HELPERS ====================
def set_mode(name):
    """Set vehicle flight mode"""
    mode_id = vehicle.mode_mapping()[name]
    vehicle.mav.set_mode_send(
        vehicle.target_system,
        mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
        mode_id
    )
    print(f"Mode set to: {name}")

def arm():
    """Arm the vehicle"""
    vehicle.mav.command_long_send(
        vehicle.target_system,
        vehicle.target_component,
        mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
        0,      
        1,      
        21196,  
        0, 0, 0, 0, 0  
    )
    print("Arming command sent")

def get_position():
    """Get current vehicle position (lat, lon, alt)"""
    msg = vehicle.recv_match(type='GLOBAL_POSITION_INT', blocking=True)
    return msg.lat / 1e7, msg.lon / 1e7, msg.relative_alt / 1000

def set_home(lat, lon, alt):
    """Set home position"""
    print("Setting home position...")
    vehicle.mav.command_long_send(
        vehicle.target_system,
        vehicle.target_component,
        mavutil.mavlink.MAV_CMD_DO_SET_HOME,
        0,  
        0, 
        0, 0, 0,  
        lat,
        lon,
        alt
    )
    ack = vehicle.recv_match(type='COMMAND_ACK', blocking=True, timeout=5)
    if ack:
        print("Home position set")

# ==================== TAKEOFF ====================
def upload_takeoff_mission(alt):
    """Upload takeoff mission for fixed-wing aircraft"""
    print("Uploading takeoff mission...")
    
    
    vehicle.mav.mission_clear_all_send(
        vehicle.target_system,
        vehicle.target_component
    )
    time.sleep(1)
    
    # Send mission count
    vehicle.mav.mission_count_send(
        vehicle.target_system,
        vehicle.target_component,
        1
    )
    
    # Wait for mission request
    while True:
        msg = vehicle.recv_match(
            type=['MISSION_REQUEST', 'MISSION_REQUEST_INT'],
            blocking=True
        )
        if msg.seq == 0:
            break
    
    # Send takeoff waypoint
    vehicle.mav.mission_item_send(
        vehicle.target_system,
        vehicle.target_component,
        0,
        mavutil.mavlink.MAV_FRAME_GLOBAL_RELATIVE_ALT,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
        0,   # Current
        1,   # Auto-continue
        20,  # Minimum pitch
        0, 0, 0,  # Unused
        HOME_LAT,
        HOME_LON,
        alt
    )
    
    ack = vehicle.recv_match(type='MISSION_ACK', blocking=True)
    print("Takeoff mission uploaded")

# ==================== GUIDED MODE COMMAND ====================
def fly_to_location(lat, lon, alt):
    """Send waypoint command in GUIDED mode"""
    vehicle.mav.mission_item_int_send(
        vehicle.target_system,
        vehicle.target_component,
        0,
        mavutil.mavlink.MAV_FRAME_GLOBAL_RELATIVE_ALT_INT,
        mavutil.mavlink.MAV_CMD_NAV_WAYPOINT,
        2,  # GUIDED mode waypoint
        0,  # Current
        0, 0, 0, 0,  # Unused
        int(lat * 1e7),
        int(lon * 1e7),
        alt
    )

# ==================== MAIN LOOP ====================
def main():
    print("AUTONOMOUS ADVERSARY CHASE MISSION")
    
    # Connect to vehicle
    print("\nWaiting for heartbeat...")
    vehicle.wait_heartbeat()
    print(" Connected to vehicle\n")
    
    # Setup
    set_home(HOME_LAT, HOME_LON, 0)
    upload_takeoff_mission(FLY_ALTITUDE)
    
    # Takeoff sequence
    set_mode("AUTO")
    time.sleep(0.3)
    arm()
    
    # Wait for altitude
    print("\nWaiting for takeoff...")
    while True:
        _, _, alt = get_position()
        print(f"Altitude: {alt:.1f}m", end='\r')
        if alt > 100:
            print("\n Airborne!")
            break
        time.sleep(0.3)
    
    # Switch to GUIDED mode
    set_mode("GUIDED")
    time.sleep(2)
    
    # Generate first target
    target_lat, target_lon = generate_random_waypoint(HOME_LAT, HOME_LON, RADIUS)
    print(f"\ First target: {target_lat:.6f}, {target_lon:.6f}")
    print("=" * 60)
    
    score = 0
    
    # Main chase loop
    while True:
        fly_to_location(target_lat, target_lon, FLY_ALTITUDE)
        
        for _ in range(2):
            lat, lon, alt = get_position()
            d = get_distance_metres(lat, lon, target_lat, target_lon)
            print(f"Distance: {d:6.1f}m | Alt: {alt:5.1f}m | Score: {score}", end='\r')
            
            if d < 50:
                score += 1
                print(f"\n{'='*50}")
                print(f" TARGET REACHED! Score: {score}")
                print(f"{'='*50}")
                target_lat, target_lon = generate_random_waypoint(HOME_LAT, HOME_LON, RADIUS)
                print(f" New target: {target_lat:.6f}, {target_lon:.6f}\n")
                break
            
            time.sleep(0.3)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nMission terminated by user")