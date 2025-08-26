from kafka import KafkaProducer,KafkaConsumer
import json
import logging

class Consumer:
    def __init__(self, topic):
        self.topic = topic

    def get_consumer(self):
        consumer = KafkaConsumer(self.topic,
                                 group_id='my-group',
                                 value_deserializer=lambda m: json.loads(m.decode('ascii')),
                                 bootstrap_servers=['localhost:9092'],
                                 consumer_timeout_ms=100000)
        return consumer

