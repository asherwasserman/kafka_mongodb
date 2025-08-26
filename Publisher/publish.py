
def publish_message(producer,topic,message):
    producer.send(topic, message)