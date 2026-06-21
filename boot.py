# boot.py -- run on boot-up
import webrepl
import ntptime
import connection
import uping
import sensor as sn
import auth

essential_dependencies = ["webrepl", "ntptime", "connection", "uping", "sensor"]

# Check if all essential local dependencies are available
for dep in essential_dependencies:
    try:
        exec(f"import {dep}")
        print("local Dependencies ----------------------checked")
    except ImportError:
        print("local Dependencies ----------------------unchecked")
        print(f"Missing essential dependency: {dep}")
        raise SystemExit("Critical dependency missing. Device cannot operate.")

# Connect to WiFi network
try:
#  connection.do_connect("home.json")
    connection.do_connect("hotspot.json")
    print("WiFi connection ----------------------checked")
except Exception as e:
    print("wifi connection ----------------------unchecked")
    print("Failed to connect to WiFi:", str(e))
    raise SystemExit("WiFi connection failed. Device cannot operate.")

# Check if the module is available. If not, try to download it.
try:
    from max30102 import MAX30102
    print("senosr Dependency ----------------------checked")
except ImportError as e:
    # Module not available. Try to connect to Internet to download it.
    print(f"Import error: {e}")
    print("Trying to connect to the Internet to download the module.")
    try:
        # Try to leverage upip package manager to download the module.
        import upip
        upip.install("micropython-max30102")
    except ImportError:
        # upip not available. Try to leverage mip package manager to download the module.
        print("upip not available in this port. Trying with mip.")
        import mip
        mip.install("github:n-elia/MAX30102-MicroPython-driver")
        try: 
            from max30102 import MAX30102
            print("sensor Dependency ----------------------checked(after download)")
        except ImportError as e:
            print("sensor Dependency ----------------------unchecked")
            print(f"Import error: {e}")
            raise SystemExit("Failed to download the module. Device cannot operate.")


# Sync the time clock of the board
ntptime.settime()

# Attempt to ping the server up to 3 times
ping_attempts = 0
while ping_attempts < 3:
    try:
        uping.ping_server("facebook.com")
        print("Server availability ----------------------checked")
        break  # Exit the loop if ping is successful
    except Exception as e:
        print("Server availability ----------------------unchecked")
        print(f"Failed to ping server: {str(e)}")
        ping_attempts += 1
        if ping_attempts < 3:
            print("Retrying...")
        else:
            raise SystemExit("Server unreachable. Device cannot operate.")
try:
    auth.authenticate()
    print("authentification ----------------------checked")
except Exception as e:
    print("authentification ----------------------unchecked")
    print("Failed to get auth from the server:", str(e))
    raise SystemExit("Auth failed. Device cannot operate.")
# Sensor setup
try:
    sn.sensor_rec()
    print("Sensor recognition ----------------------checked")
except Exception as e:
    print("Sensor recognition ----------------------unchecked")
    print("Failed to recognize sensor:", str(e))
    raise SystemExit("Sensor setup failed. Device cannot operate.")



# Starting WebREPL
try:
    webrepl.start()
except TypeError:
    import webrepl_setup
    webrepl.start()
