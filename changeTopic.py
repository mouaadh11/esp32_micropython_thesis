import json

def changeMqttTopic(response_string):
    print("hello")
    
    response_data = json.loads(response_string)

    # Extract the new topic
    new_topic = response_data["Topic"]
    print("new topic", new_topic)
    # Load the config data (assuming 'config.json' is accessible)
    try:
        with open('broker_config.json', 'r') as f:
            config_data = json.load(f)
    except OSError:
        print("error in loading")
        print("Error opening config.json")
        exit()

    # Update the topic value
    config_data["topic"] = new_topic

    # Save the modified config data
    try:
        with open('broker_config.json', 'w') as f:
            json.dump(config_data, f)
    except OSError:
        print("Error saving config.json")
        exit()

    print("Successfully updated topic in config.json!")
