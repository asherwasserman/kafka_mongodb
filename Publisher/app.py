from fastapi import FastAPI
import uvicorn
from Publisher import data
from Publisher import  publish
from Publisher import producer


app = FastAPI()

@app.get("/20_texts")
def read_data():
    interesting = data.interesting
    not_interesting = data.not_interesting
    both = interesting + not_interesting
    publish.publish_message(producer.get_producer(), "topic1", interesting)
    publish.publish_message(producer.get_producer(), "topic2",not_interesting)
    return both

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port = 8040)