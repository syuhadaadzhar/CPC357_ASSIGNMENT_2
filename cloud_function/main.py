import base64
import json
from google.cloud import bigquery
import functions_framework

@functions_framework.cloud_event
def process_sensor_data(cloud_event):
    # 1. Decode payload
    data_payload = base64.b64decode(cloud_event.data["message"]["data"]).decode()
    payload = json.loads(data_payload)
    print(f"Processing payload: {payload}")

    # 2. Extract variables
    d_id = payload.get('device_id')
    temp = payload.get('temperature')
    hum = payload.get('humidity')
    ts = payload.get('timestamp')

    # 3. Safety Logic
    if temp is not None and temp > 8.0:
        print(f"CRITICAL ALERT: Device {d_id} exceeds 8°C!")

    # 4. Write to BigQuery
    client = bigquery.Client()
    
    table_id = "assignment-2-cpc357-484605.iot_data.telemetry"

    rows_to_insert = [
        {
            "device_id": d_id,
            "temperature": temp, 
            "humidity": hum, 
            "timestamp": ts
        }
    ]

    errors = client.insert_rows_json(table_id, rows_to_insert)

    if errors == []:
        print(f"Success: Recorded data for {d_id}")
    else:
        print(f"BigQuery Error: {errors}")
