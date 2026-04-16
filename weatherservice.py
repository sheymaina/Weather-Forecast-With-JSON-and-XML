import random
import json
import xml.etree.ElementTree as ET

cities = ["Nairobi", "Mombasa", "Kisumu", "Eldoret"]

def generate_weather():
    data = []
    for city in cities:
        weather = {
            "city": city,
            "temperature": random.randint(15, 30),
            "humidity": random.randint(40, 90),
            "condition": random.choice(["Sunny", "Cloudy", "Rainy"])
        }
        data.append(weather)
    return data

def to_json(data):
    return json.dumps(data, indent=4)

def to_xml(data):
    root = ET.Element("WeatherData")

    for entry in data:
        city = ET.SubElement(root, "City")

        name = ET.SubElement(city, "Name")
        name.text = entry["city"]

        temp = ET.SubElement(city, "Temperature")
        temp.text = str(entry["temperature"])

        humidity = ET.SubElement(city, "Humidity")
        humidity.text = str(entry["humidity"])

        condition = ET.SubElement(city, "Condition")
        condition.text = entry["condition"]

    return ET.tostring(root, encoding='unicode')

data = generate_weather()
print(to_json(data))
print(to_xml(data))
