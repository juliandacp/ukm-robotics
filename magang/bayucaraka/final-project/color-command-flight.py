import cv2
import numpy as np
import time
import math
from pymavlink import mavutil

# --- KONFIGURASI --- 
connection_string = 'tcp:localhost:5763'
vehicle           = mavutil.mavlink_connection(connection_string)

# --- HOME LOCATION ---
HOME_LAT     = -26.1873072313893
HOME_LON     = 129.136272668839
FLY_ALTITUDE = 700 # Meter

ROLL_ANGLE        = 45   # Degree
MIN_AREA          = 7000 # Pixel
SEND_INTERVAL     = 0.1  # Second
HEADING_TOLERANCE = 5.0  # Degree

# --- MAV HELP ---
def set_mode(name):
    mode_id = vehicle.mode_mapping()[name]
    vehicle.mav.set_mode_send(
        vehicle.target_system,
        mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
        mode_id
    )
    print("Mode:", name)

def arm():
    vehicle.mav.command_long_send(
        vehicle.target_system,
        vehicle.target_component,
        mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
        0,            # Confirmation
        1,            # Arm
        21196,        # Force
        0, 0, 0, 0, 0 # Param 3-7: Unused
    )
    print("ARM SENT...\n")

def set_home(lat, lon, alt):
    print("Setting Home Position...")
    vehicle.mav.command_long_send(
        vehicle.target_system,
        vehicle.target_component,
        mavutil.mavlink.MAV_CMD_DO_SET_HOME,
        0,       # Confirmation  
        0,       # Current Location
        0, 0, 0, # Param 2-4: Unused
        lat, lon, alt
    )
    ack = vehicle.recv_match(type='COMMAND_ACK', blocking=True, timeout=5)
    if ack:
        print("[INFO] Home Position Locked\n")

def upload_takeoff_mission(lat, lon, alt):
    print("Uploading Takeoff Mission...")
    vehicle.mav.mission_clear_all_send(
        vehicle.target_system, 
        vehicle.target_component
    )

    time.sleep(1)
    vehicle.mav.mission_count_send(
        vehicle.target_system, 
        vehicle.target_component, 
        1
    )

    while True:
        msg = vehicle.recv_match(
            type = ['MISSION_REQUEST', 'MISSION_REQUEST_INT'], 
            blocking=True
        )
        if msg.seq == 0:
            break
    
    vehicle.mav.mission_item_send(
        vehicle.target_system, 
        vehicle.target_component,
        0, 
        mavutil.mavlink.MAV_FRAME_GLOBAL_RELATIVE_ALT,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
        0,    # Current
        1,    # Auto-Continue
        15,   # Minimum Pitch
        0, 0, # Param 2-3: Unused 
        0,    # Yaw
        lat, lon, alt
    )
    vehicle.recv_match(type='MISSION_ACK', blocking=True)
    print("[INFO] Takeoff Uploaded\n")

# --- STATUS ---
def get_position():
    msg = vehicle.recv_match(type='GLOBAL_POSITION_INT', blocking=True)
    return msg.lat/1e7, msg.lon/1e7, msg.relative_alt/1000

def get_altitude():
    msg = vehicle.recv_match(type='GLOBAL_POSITION_INT', blocking=True, timeout=1)
    if msg:
        return msg.relative_alt/1000.0
    return FLY_ALTITUDE

def get_heading():
    msg = vehicle.recv_match(type='VFR_HUD', blocking=True, timeout=1)
    if msg:
        return float(msg.heading)
    msg2 = vehicle.recv_match(type='GLOBAL_POSITION_INT', blocking=True, timeout=1)
    if msg2:
        return msg2.hdg / 100.0
    return 0.0

# --- HEADING DIFFERENCE ---
def heading_diff(current, target):
    diff = (target - current + 360) % 360
    if diff > 180:
        diff -= 360
    return diff

# --- ROLL ---
def send_roll_command(roll_deg):
    current_alt = get_altitude()
    alt_error = FLY_ALTITUDE - current_alt
    pitch_correction_deg = max(-5.0, min(5.0, alt_error * 0.5))

    roll_rad  = math.radians(roll_deg)
    pitch_rad = math.radians(pitch_correction_deg)
    yaw_rad   = 0.0

    # Quaternion
    cy = math.cos(yaw_rad   * 0.5)
    sy = math.sin(yaw_rad   * 0.5)
    cp = math.cos(pitch_rad * 0.5)
    sp = math.sin(pitch_rad * 0.5)
    cr = math.cos(roll_rad  * 0.5)
    sr = math.sin(roll_rad  * 0.5)

    q = [
        cr*cp*cy + sr*sp*sy, #w
        sr*cp*cy - cr*sp*sy, #x
        cr*sp*cy + sr*cp*sy, #y
        cr*cp*sy - sr*sp*cy  #z
    ]

    vehicle.mav.set_attitude_target_send(
        0,                        # Time Boot
        vehicle.target_system,
        vehicle.target_component,
        0b00000100,               # Mask
        q,                        # Quaternion
        0, 0, 0,                  # Param 6-8: Unused
        0.6                       # Throttle
    )

# --- COLOR RANGES ---
def define_color_ranges():
    return {
        'Red': {
            'lower' : np.array([0,   150,  50]),
            'upper' : np.array([5,   255, 255]),
            'lower2': np.array([160, 150,  50]),
            'upper2': np.array([180, 255, 255]),
            'bgr'   : (0, 0, 255),
            'action': 'Roll Right'
        },
        'Yellow': {
            'lower' : np.array([20, 100,  50]),
            'upper' : np.array([35, 255, 255]),
            'bgr'   : (0, 255, 255),
            'action': 'Roll Left'
        },
        'Green': {
            'lower' : np.array([40,  60,  60]),
            'upper' : np.array([85, 255, 255]),
            'bgr'   : (0, 200, 0),
            'action': 'Default'
        },
        'Blue': {
            'lower' : np.array([90,  100,  50]),
            'upper' : np.array([130, 255, 255]),
            'bgr'   : (255, 0, 0),
            'action': 'RTL'
        },
    }

# --- DOMINANT COLOR ---
def detect_dominant_color(frame, color_ranges):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    best_color = None
    best_box   = None
    best_area  = MIN_AREA
    results    = []

    for color_name, cfg in color_ranges.items():
        mask = cv2.inRange(hsv, cfg['lower'], cfg['upper'])
        if 'lower2' in cfg:
            mask2 = cv2.inRange(hsv, cfg['lower2'], cfg['upper2'])
            mask  = cv2.bitwise_or(mask, mask2)

        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
        mask   = cv2.morphologyEx(mask, cv2.MORPH_OPEN,  kernel)
        mask   = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area > MIN_AREA:
                x, y, w, h = cv2.boundingRect(cnt)
                results.append((color_name, (x, y, w, h), area, cfg['bgr'], cfg['action']))
                if area > best_area:
                    best_area  = area
                    best_color = color_name
                    best_box   = (x, y, w, h)

    return best_color, results

# --- BOUNDIX BOX ---
def draw_bbox(frame, results, dominant_color):
    for (color_name, box, area, bgr_color, action) in results:
        x, y, w, h = box
        if color_name == dominant_color:
            thickness = 3
        else:
            thickness = 1
        cv2.rectangle(frame, (x, y), (x+w, y+h), bgr_color, thickness)
        label = f"{color_name}"
        font_scale  = 0.6
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, font_scale, 2)
        cv2.rectangle(frame, (x, y-th-8), (x+tw+4, y), bgr_color, -1)
        cv2.putText(frame, label, (x+2, y-4), cv2.FONT_HERSHEY_SIMPLEX, font_scale, (0, 0, 0), 1)
    return frame

# --- HUD ---
def draw_hud(frame, dominant_color, turn_state, current_heading, color_ranges):
    h_frame, w_frame = frame.shape[:2]
    overlay = frame.copy()
    cv2.rectangle(overlay, (0, 0), (260, 125), (30, 30, 30), -1)
    cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)

    if dominant_color:
        if dominant_color in color_ranges:
            cfg         = color_ranges[dominant_color]
            status_text = f"Color     : {dominant_color}"
            cmd_text    = f"Action    : {cfg['action']}"
        else:
            status_text = "Color     : Not Detected"
            cmd_text    = "Action    : Default"
    else:
        status_text = "Color     : Not Detected"
        cmd_text    = "Action    : Default"

    if turn_state['turning']:
        hdg_text  = f"Heading  : {turn_state['start_heading']:.1f} Deg"
        roll_text = f"Roll      : {turn_state['roll_cmd']:+.0f} Deg"
    else:
        hdg_text  = f"Heading  : {current_heading:.1f} Deg"
        roll_text = f"Roll      : 0 Deg"

    cv2.putText(frame, status_text, (10, 25),  cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200, 200, 200), 1)
    cv2.putText(frame, cmd_text,    (10, 50),  cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200, 200, 200), 1)
    cv2.putText(frame, hdg_text,    (10, 78),  cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200, 200, 200), 1)
    cv2.putText(frame, roll_text,   (10, 103), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200, 200, 200), 1)
    return frame

# --- MAIN LOOP ---
def main():
    print("===== COLOR GUIDED AUTONOMOUS MISSION =====")
    print("Red    = Roll Right")
    print("Yellow = Roll Left")
    print("Gren   = Default")
    print("Blue   = RTL\n")

    vehicle.wait_heartbeat()
    set_home(HOME_LAT, HOME_LON, 0)
    upload_takeoff_mission(HOME_LAT, HOME_LON, FLY_ALTITUDE)
    set_mode("AUTO")
    time.sleep(2)
    arm()

    print("[INFO] Waiting for Plane to Become Airborne (ALT > 680m)...\n")
    while True:
        _, _, alt = get_position()
        print(f"Altitude: {alt:.1f} m", end="\r")
        if alt > 680:
            print("[INFO] AIRBORNE - Mode GUIDED\n")
            break

    set_mode("GUIDED")

    cam = cv2.VideoCapture(0)
    cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    if not cam.isOpened():
        print("[CAM] Webcam Cannot be Opened\n")
        exit()
    print("\n[CAM] Webcam Activated\n")

    color_ranges = define_color_ranges()

    turn_state = {
        'turning'        : False,
        'start_heading'  : 0.0,
        'target_heading' : 0.0,
        'roll_cmd'       : 0.0,
        'triggered_color': None,
    }
    action_counter = {
        'Roll Right': 0,
        'Roll Left' : 0
    }
    color_counter = {
        'Red'   : 0,
        'Yellow': 0,
        'Green' : 0,
        'Blue'  : 0
    }

    last_send_time = 0
    print("START...\n")

    while True:
        ret, frame = cam.read()
        if not ret:
            continue

        frame = cv2.flip(frame, 1)

        dominant_color, all_results = detect_dominant_color(frame, color_ranges)

        current_heading = get_heading()

        if dominant_color == 'Blue':
            print("[INFO] BLUE DETECTED - Switching to RTL Mode...")
            color_counter['Blue'] += 1
            set_mode("RTL")
            break

        now = time.time()

        if not turn_state['turning']:
            if dominant_color in ('Red', 'Yellow', 'Green') and dominant_color != turn_state['triggered_color']:
                start_hdg = current_heading
                if dominant_color == 'Red':
                    target_hdg = (start_hdg + 70) % 360.0
                    roll_cmd   = ROLL_ANGLE
                    action_counter['Roll Right'] += 1
                    color_counter['Red']         += 1
                elif dominant_color == 'Yellow':
                    target_hdg = (start_hdg - 70) % 360.0
                    roll_cmd   = -ROLL_ANGLE
                    action_counter['Roll Left'] += 1
                    color_counter['Yellow']     += 1
                else:  
                    target_hdg = start_hdg      
                    roll_cmd   = 0.0
                    color_counter['Green'] += 1

                turn_state['turning']         = True
                turn_state['start_heading']   = start_hdg
                turn_state['target_heading']  = target_hdg
                turn_state['roll_cmd']        = roll_cmd
                turn_state['triggered_color'] = dominant_color

                print(f"Color    : {dominant_color}")
                print(f"Heading  : {start_hdg:.1f} Deg")
                print(f"Roll     : {roll_cmd:+.0f} Deg\n")

            else:
                if now - last_send_time >= SEND_INTERVAL:
                    send_roll_command(0.0)
                    last_send_time = now

        else:
            diff = heading_diff(current_heading, turn_state['target_heading'])
            if abs(diff) <= HEADING_TOLERANCE:
                send_roll_command(0.0)
                time.sleep(0.2)
                send_roll_command(0.0)
                turn_state['turning']  = False
                turn_state['roll_cmd'] = 0.0
            else:
                if now - last_send_time >= SEND_INTERVAL:
                    send_roll_command(turn_state['roll_cmd'])
                    last_send_time = now

        if dominant_color not in ('Red', 'Yellow'):
            if not turn_state['turning']:
                turn_state['triggered_color'] = None

        frame = draw_bbox(frame, all_results, dominant_color)
        frame = draw_hud(frame, dominant_color, turn_state, current_heading, color_ranges)

        cv2.imshow("Color Guided Autonomous Mission | Press Q to Exit", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    send_roll_command(0.0)
    time.sleep(0.5)
    cam.release()
    cv2.destroyAllWindows()
    print("\n[INFO] Mission Complete...\n")

    total_color = (
        color_counter['Red'] +
        color_counter['Yellow'] +
        color_counter['Green'] +
        color_counter['Blue']
    )

    print("===== RESUME =====")
    print("Action :")
    print(f"Roll Right : {action_counter['Roll Right']}")
    print(f"Roll Left  : {action_counter['Roll Left']}")

    print("\nColor :")
    print(f"Red    : {color_counter['Red']}")
    print(f"Yellow : {color_counter['Yellow']}")
    print(f"Green  : {color_counter['Green']}")
    print(f"Blue   : {color_counter['Blue']}")
    print(f"Total  : {total_color}")

if __name__ == '__main__':
    main()