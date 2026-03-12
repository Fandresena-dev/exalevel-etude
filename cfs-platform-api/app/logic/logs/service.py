from sqlalchemy import DateTime, cast
from sqlalchemy.orm import Session, joinedload
from logic.logs import log
from app.util.util import Util
from datetime import datetime

class Service:
    @staticmethod
    def get_logs(current_user: dict, db_session: Session):
        if (current_user['type'] == 'SUPERUSER'):
            # return db_session.query(log.Log).all()
            return (db_session.query(log.Log).order_by(cast(log.Log.message["timestamp"].astext,DateTime).desc()).all())
        else:
            return db_session.query(log.Log).all()
            #return db_session.query(log.Log).filter(log.Log.user_id == current_user['id']).all()

    @staticmethod
    def feed_log(action: str, log_data: dict, db_session: Session, level: str = 'INFO'):
        data: dict = {}
        data['message'] = log_data
        data['message']['timestamp'] = datetime.now().replace(microsecond=0).isoformat()
        new_log = log.Log(**data)
        db_session.add(new_log)
        db_session.commit()

    @staticmethod
    def feed_log2(action: str, log_data: dict, db_session: Session):
        data: dict = {}
        data['message'] = log_data
        data['message']['timestamp'] = datetime.now().replace(microsecond=0).isoformat()
        new_log = log.Log(**data)
        db_session.add(new_log)
        db_session.commit()
