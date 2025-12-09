from setuptools import setup, find_packages

setup(
    name="mqtt_logging_python",
    version="1.0.0",
    packages=find_packages(), # Automatically finds source folders containing __init__.py
    install_requires=[
        "paho-mqtt"
    ],
    
    # Metadata
    description="Simple MQTT Logging Handler",
    author="Johannes Sirsch",
    python_requires='>=3.8',
)