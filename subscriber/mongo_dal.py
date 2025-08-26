from pymongo import MongoClient


class mongoDAL:
    def __init__(self, host="localhost", port=27017, db_name="reports", collection_name=None):
        self.client = MongoClient(host, port)
        self.db = self.client[db_name]
        self.collection = self.db[collection_name]

    def get_all_messages(self):

        return list(self.collection.find({ }, {"_id": 0}))

    def add(self, message):
        self.collection.insert_one(message)
        return {"status": "success", "message": "added"}