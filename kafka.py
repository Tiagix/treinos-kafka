import requests
import json
from quixstreams import Application

response = requests.get('https://api.open-meteo.com/v1/forecast', 
             params={
                 'latitude': -23.55,
                 'longitude': -46.60,
                 'current': 'temperature_2m'
             })

tempo = response.json()

app = Application(
    broker_address = 'localhost:9092',
    loglevel = 'DEBUG')

with app.get_producer() as producer:
    producer.produce(
        topic = 'dados_clima',
        key ='sao_paulo',
        value = json.dumps('tempo')
    )