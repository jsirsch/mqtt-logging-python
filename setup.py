from setuptools import setup, find_packages

setup(
    name="mqtt_logging_python",
    version="1.1.2",
    py_modules=["mqtt_handler"],
    install_requires=[
        "paho-mqtt"
    ],
    
    # Metadata
    description="Simple MQTT Logging Handler",
    author="Johannes Sirsch",
    python_requires='>=3.8',
)