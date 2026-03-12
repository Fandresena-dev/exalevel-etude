from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.util.database import Base

class FileUpload(Base):
    __tablename__ = "t_file_object"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    path: Mapped[str] = mapped_column(String, nullable=False)
    object_name: Mapped[str] = mapped_column(String, nullable=False)
    s3_key: Mapped[str] = mapped_column(String, nullable=False)
    type: Mapped[str] = mapped_column(String, nullable=False)
    object_size: Mapped[int | None] = mapped_column(Integer, nullable=True, default=0)

    client_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("t_client.id"))
    # client: Mapped["Client"] = relationship("Client", back_populates="file_uploads")
