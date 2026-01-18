import time
import json
import random
from datetime import datetime
from google.cloud import pubsub_v1

# 1. SETUP - Replace with your details
PROJECT_ID = "assignment-2-cpc357-484605"
TOPIC_ID = "sensor-data"

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

print(f"--- Starting Medical Fridge Simulator (Project: {PROJECT_ID}) ---")

def send_data(device_id, temp, hum):
    data = {
        "device_id": device_id,
        "temperature": temp,
        "humidity": hum,
        "timestamp": datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    # Convert to JSON and Encode to bytes
    message_json = json.dumps(data)
    message_bytes = message_json.encode("utf-8")
    
    # Publish to GCP
    future = publisher.publish(topic_path, data=message_bytes)
    print(f" [✓] Sent: {device_id} | Temp: {temp}°C | Hum: {hum}% | ID: {future.result()}")

# 2. SIMULATION LOOP (Sends 20 points then stops)
try:
    for i in range(30):
        # Simulate normal medical fridge range (2.0 to 8.0)
        # Occasionally simulate an "Excursion" (over 8.0) to test safety logic
        current_temp = round(random.uniform(2.0, 9.0), 2) 
        current_hum = round(random.uniform(35.0, 50.0), 2)
        
        send_data("FRIDGE-001", current_temp, current_hum)
        
        time.sleep(3) # Send every 3 seconds

except KeyboardInterrupt:
    print("\nSimulation stopped.")

print("--- Simulation Complete ---")