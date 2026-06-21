import urequests as requests
import changeTopic 

# Define your server details
SERVER_IP = "http://192.168.228.80:5000"
# Function to authenticate with the server
def authenticate():
    # HTTP request to authentication endpoint
    auth_data = {"sid": 1}
    try:
            response = requests.post("{}/DDIG/SDPR".format(SERVER_IP), json=auth_data)
            if (response.status_code == 200 or response.status_code == 201 ) :
                # Authentication successful
                print("Authentication successful")
                print("Response from server:", response.text)  # Print response from the server
                changeTopic.changeMqttTopic(response.text)
                return True
            else:
                # Authentication failed
                print("Authentication failed")
                print("Response from server:", response.text)  # Print response from the server
                raise SystemExit("auth connection failed. Device cannot operate.")
                return False
    except Exception as e:
        # Request timed out or encountered other errors
        raise SystemExit(f"status: {response.status_code}\n msg: {response.text} ")
    