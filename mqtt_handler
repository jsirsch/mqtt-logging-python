import logging
import json
import time
import socket
import traceback
import paho.mqtt.client as mqtt

class MQTTHandler(logging.Handler):
    def __init__(self, broker_address, topic, broker_port=1883, client_id=None, qos=1):
        super().__init__()
        self.topic = topic
        self.qos = qos
        
        if not client_id:
            client_id = f"logger-{socket.gethostname()}"
            
        self.client = mqtt.Client(
            client_id=client_id, 
            callback_api_version=mqtt.CallbackAPIVersion.VERSION2, 
            protocol=mqtt.MQTTv5
        )
        
        try:
            self.client.connect(broker_address, broker_port, keepalive=60)
            self.client.loop_start()
        except Exception as e:
            print(f"Failed to connect to MQTT Broker: {e}")

    def emit(self, record):
        try:
            # 1. Handle Exception / Stack Trace
            # If the log call included exc_info=True, format it into a string
            stack_trace = None
            if record.exc_info:
                # formatException returns the full traceback as a string
                stack_trace = self.format(record) 
                # OR explicitly: logging.Formatter().formatException(record.exc_info)

            # 2. Build the Structured Payload
            payload = {
                "timestamp": time.time(),
                "service": "my-microservice-01", 
                "level": record.levelname,
                "message": record.getMessage(), # Get just the message string
                "module": record.module,
                "line_number": record.lineno,
                # Add the stack trace only if it exists
                "exception": stack_trace 
            }
            
            # 3. Publish
            # If it's an ERROR, we can even prioritize it or flag the topic
            json_payload = json.dumps(payload)
            self.client.publish(self.topic, json_payload, qos=self.qos)
            
        except Exception:
            self.handleError(record)

    def close(self):
        self.client.loop_stop()
        self.client.disconnect()
        super().close()

if __name__ == "__main__":
    logger = logging.getLogger("MyMicroservice")
    logger.setLevel(logging.DEBUG) # Capture everything

    # Add the MQTT Handler
    mqtt_handler = MQTTHandler(broker_address="localhost", topic="logs/app")
    
    # Set a format
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    mqtt_handler.setFormatter(formatter)
    
    logger.addHandler(mqtt_handler)

    # Add a Console Handler (for local visibility)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Usage example (produce some output):
    print("--- Application Starting ---")
    
    logger.info("Application started successfully.")
    time.sleep(1)
    
    logger.debug("Connecting to database...")
    time.sleep(1)
    
    user_id = 42
    logger.info(f"User {user_id} logged in.")
    
    try:
        # Simulate an error
        x = 1 / 0
    except ZeroDivisionError:
        logger.error("Calculation failed!", exc_info=True) # exc_info adds the traceback!

    print("--- Done. Check your MQTT Consumer ---")
    
    # Give the background thread a moment to flush the network buffer before exiting
    time.sleep(1)