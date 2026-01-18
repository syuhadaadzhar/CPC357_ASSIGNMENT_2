# Medical Cold-Chain IoT Monitoring System

## 1. Project Overview
This project is a Cloud-integrated IoT solution designed to monitor the "Cold-Chain" logistics of medical supplies. It ensures that environmental conditions remain within the mandatory safety range of 2°C to 8°C using an automated serverless pipeline on Google Cloud Platform (GCP).

## 2. System Architecture
The system follows an event-driven architecture:
1. **Edge Layer:** A Python-based simulator representing a medical fridge sensor.
2. **Ingestion Layer:** GCP Pub/Sub receives JSON telemetry data.
3. **Processing Layer:** A 2nd Gen Cloud Run Function (Python 3.12) validates data and checks for temperature excursions.
4. **Storage Layer:** BigQuery serves as the data warehouse for audit-compliant logging.
5. **Visualization Layer:** Looker Studio provides real-time health gauges and historical trends.



## 3. Repository Structure
- `cloud_function/main.py`: The logic for the GCP Cloud Function.
- `cloud_function/requirements.txt`: Dependencies for the Cloud Function.
- `local_simulator/simulator.py`: Local Python script to simulate IoT device data.
- `.gitignore`: Ensures private service account keys are not exposed.
- `README.md`: Project documentation and setup guide.

## 4. Development Environment Setup

### GCP Configuration
1. **Pub/Sub Topic:** Created a topic named `sensor-data`.
2. **BigQuery Table:** Created a dataset `iot_data` and a table `telemetry` with the following schema:
   - `device_id` (STRING)
   - `temperature` (FLOAT)
   - `humidity` (FLOAT)
   - `timestamp` (TIMESTAMP)
3. **IAM Roles:** Created a service account with:
   - `BigQuery Data Editor`
   - `BigQuery User`
   - `Cloud Run Invoker`

### Local Setup
## 1. Clone this repository.
## 2. Place your GCP Service Account JSON key in the root folder.
## 3. Install dependencies:
pip install google-cloud-pubsub google-cloud-bigquery

## 4. Set the environment variable (Ensure your .json file is in the root)
Windows: set GOOGLE_APPLICATION_CREDENTIALS="assignment-2-cpc357-484605-effbd977ba42.json"
Mac/Linux: export GOOGLE_APPLICATION_CREDENTIALS="assignment-2-cpc357-484605-effbd977ba42.json"

## 5. Navigate to the simulator folder and run:
cd local_simulator
python simulator.py

### Project Validation
This project was validated through end-to-end testing:
- **Real-time Ingestion:** Verified via the Pub/Sub 'Pull' subscription console.
- **Processing Logs:** Cloud Function logs confirm successful BigQuery inserts and temperature alerts.
- **Monitoring:** A Looker Studio dashboard provides a visual gauge for temperature and humidity.