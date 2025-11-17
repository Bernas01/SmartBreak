#!/usr/bin/env python3
import time
import json
import argparse
import random
from datetime import datetime
import paho.mqtt.client as mqtt

parser = argparse.ArgumentParser(description="SmartBreak IoT Telemetry Simulator")
parser.add_argument('--broker', default='broker.hivemq.com')
parser.add_argument('--port', type=int, default=1883)
parser.add_argument('--device', default='device1')
parser.add_argument('--interval', type=float, default=3.0)
args = parser.parse_args()

client = mqtt.Client()
client.connect(args.broker, args.port, 60)

TOPIC = f"smartbreak/{args.device}/telemetry"

print(" SmartBreak Simulator iniciado!")
print(f" Enviando dados para: {TOPIC}")
print(f" Broker: {args.broker}:{args.port}")
print("--------------------------------------")

try:
    while True:

        temp = round(random.uniform(22, 34), 2)   
        hum = round(random.uniform(30, 80), 2)    
        light = random.randint(10, 90)           
        stress = round(100 - hum, 2)             
        needBreak = temp > 29                    

        payload = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "temperature": temp,
            "humidity": hum,
            "light": light,
            "stress": stress,
            "needBreak": needBreak
        }

        client.publish(TOPIC, json.dumps(payload))
        print(" Enviado:", payload)

        time.sleep(args.interval)

except KeyboardInterrupt:
    print("\n Simulador encerrado.")
    client.disconnect()
