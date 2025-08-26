from fastapi import FastAPI
import uvicorn
from subscriber.mongo_dal import mongoDAL
from subscriber.concumer import Consumer
import datetime

def insert():
    time_stamp = datetime.datetime.now()
    events = Consumer("topic1").get_consumer()
    collection = []
    for massage in events:
        collection.append({"text":massage.value, "time_stamp": time_stamp})
    return dal.add(collection)

# creat the fastapi application
app = FastAPI()



dal = mongoDAL(
    host="localhost",
    port=27017,
    db_name="reports",
    collection_name="interesting"
)

# route
@app.get("/")
def get_all_massages():
    insert()
    return dal.get_all_messages()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port = 8050)


