from sqlalchemy.orm import Session
from logic.file_manager.models import FileUpload
from datetime import datetime
from logic.file_manager.schemas import FileUploadCreate
from util.logging_decorator import log_action

class Service:
    def __init__(self, user_session: dict, db_session: Session):
        self.user_session = user_session
        self.db_session = db_session

    @staticmethod
    def get_objects(path: str, current_user: dict, session: Session):
        if (current_user['type'] == 'SUPERUSER'):
            query = session.query(FileUpload)
        else:
            query = session.query(FileUpload).filter(FileUpload.client_id == current_user['client_id'])

        if path:
            query = query.filter(FileUpload.path == path)
        return query.all()

    def get_object(self, id: int):
        fileObject = self.db_session.query(FileUpload).filter(FileUpload.id == id).first()
        return fileObject

    @log_action(
        action="CREATE_OBJECT",
        detail_template="Object created"
    )
    def create_object(self, object_data: FileUploadCreate):
        if (object_data.type == 'F'): # File type, I should recursevily create the directory structure
            parts = [part for part in object_data.path.split("/") if part]
            for i in range(len(parts) - 1, -1, -1):
                object_name = parts[i]
                path = "/" + "/".join(parts[:i]) if i > 0 else "/"

                # Check if folder exists
                is_folder_exist = self.db_session.query(FileUpload).filter(
                    FileUpload.object_name == object_name,
                    FileUpload.type == 'D',
                    FileUpload.client_id == self.user_session['client_id'],
                    FileUpload.path == path
                ).first()
                if not is_folder_exist:
                    new_entry = FileUpload(
                        type = 'D',
                        object_name = object_name,
                        path = path,
                        client_id = self.user_session['client_id'])
                    self.db_session.add(new_entry)

        new_object = FileUpload(**object_data.model_dump())
        self.db_session.add(new_object)
        self.db_session.commit()

        return new_object
