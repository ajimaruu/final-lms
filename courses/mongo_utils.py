from pymongo import MongoClient
import datetime


def log_user_activity(user_id, action, detail=""):
    """Fungsi untuk mengirim log aktivitas ke MongoDB"""
    # Mengarah ke nama service 'mongodb' di docker-compose
    client = MongoClient('mongodb://mongodb:27017/') 
    
    db = client['simple_lms_db']
    collection = db['activity_logs']
    
    log_data = {
        "user_id": user_id,
        "action": action,
        "detail": detail,
        "timestamp": datetime.datetime.now()
    }
    
    # Simpan ke MongoDB
    collection.insert_one(log_data)