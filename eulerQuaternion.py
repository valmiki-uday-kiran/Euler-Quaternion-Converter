import math

def normalize_quaternion(q):
    w, x, y, z = q
    norm = math.sqrt(w*w + x*x + y*y + z*z)

    if norm == 0:
        raise ValueError("Quaternion magnitude is zero!")

    return (w/norm, x/norm, y/norm, z/norm)



def euler_to_quaternion(roll, pitch, yaw):
    cy = math.cos(yaw * 0.5)
    sy = math.sin(yaw * 0.5)
    cp = math.cos(pitch * 0.5)
    sp = math.sin(pitch * 0.5)
    cr = math.cos(roll * 0.5)
    sr = math.sin(roll * 0.5)

    w = cr * cp * cy + sr * sp * sy
    x = sr * cp * cy - cr * sp * sy
    y = cr * sp * cy + sr * cp * sy
    z = cr * cp * sy - sr * sp * cy

    return normalize_quaternion((w, x, y, z))


def quaternion_to_euler(w, x, y, z):
    w, x, y, z = normalize_quaternion((w, x, y, z))

    sinr_cosp = 2 * (w * x + y * z)
    cosr_cosp = 1 - 2 * (x * x + y * y)
    roll = math.atan2(sinr_cosp, cosr_cosp)

    sinp = 2 * (w * y - z * x)
    if abs(sinp) >= 1:
        pitch = math.copysign(math.pi / 2, sinp)
    else:
        pitch = math.asin(sinp)

    siny_cosp = 2 * (w * z + x * y)
    cosy_cosp = 1 - 2 * (y * y + z * z)
    yaw = math.atan2(siny_cosp, cosy_cosp)

    return roll, pitch, yaw




while True:
    print("\n===== Euler ↔ Quaternion Converter =====")
    print("1. Euler → Quaternion")
    print("2. Quaternion → Euler")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        roll_deg = float(input("Enter Roll (degrees): "))
        pitch_deg = float(input("Enter Pitch (degrees): "))
        yaw_deg = float(input("Enter Yaw (degrees): "))

        roll = math.radians(roll_deg)
        pitch = math.radians(pitch_deg)
        yaw = math.radians(yaw_deg)

        q = euler_to_quaternion(roll, pitch, yaw)

        print("\nQuaternion Output:")
        print("w =", q[0])
        print("x =", q[1])
        print("y =", q[2])
        print("z =", q[3])

    elif choice == "2":
        w = float(input("Enter w: "))
        x = float(input("Enter x: "))
        y = float(input("Enter y: "))
        z = float(input("Enter z: "))

        r, p, y = quaternion_to_euler(w, x, y, z)

        print("\nEuler Angles Output (Degrees):")
        print("Roll  =", math.degrees(r))
        print("Pitch =", math.degrees(p))
        print("Yaw   =", math.degrees(y))

    elif choice == "3":
        print("\nProgram Exited Successfully ✅")
        break

    else:
        print("\nInvalid choice! Please enter 1, 2, or 3.")
