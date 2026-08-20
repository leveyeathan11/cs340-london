# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username="aacuser",password="cs340london"): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # Connection Variables 
        # 
        USER = username
        PASS = password
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # helper method to get new record number
    def get_next_record_id(self):
        counter = self.database.animals.find_one_and_update(
            {'_id':'animal_record_id'},
            {'$inc':{'sequence_value':1}},
            upsert=True,
            return_document=True)
        return counter['sequence_value']
                     
    # create method
    def create(self, data):
        if data is not None and isinstance(data, dict):
            data['record_num'] = self.get_next_record_id()
            result = self.database.animals.insert_one(data)
            return result.acknowledged and result.inserted_id is not None
        else: 
            raise Exception("Nothing to save, because data parameter is empty")
            return False

    # read method
    def read(self, query=None):
        if query is None:
            query = {}
            
        if isinstance(query, dict):
            cursor = self.database.animals.find(query)
            results_list = list(cursor)
            return results_list
        else:
            raise Exception("Query failed; lookup parameter must be dictionary")
            return []
        
    # update method
    def update(self, query=None, updateData=None):
        if query is None:
            query = {}
        if updateData is None:
            updateData = {}
            
        if isinstance(query, dict) and isinstance(updateData, dict):
            result = self.collection.update_many(query, updateData)
            return result.modified_count
        else:
            raise Exception("Update failed; check format of query and update data")
            return -1
    
    # delete method
    def delete(self, query=None):
        if query is None:
            query = {}
        
        if isinstance(query, dict):
            result = self.collection.delete_many(query)
            return result.deleted_count
        else:
            raise Exception("Query failed; item to delete must be dictionary")
            return -1