from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.util.database import Base

class Client(Base):
    __tablename__ = "t_client"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str | None] = mapped_column(String, index=True, nullable=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    country_code: Mapped[str] = mapped_column(String, nullable=False)
    address: Mapped[str] = mapped_column(String, nullable=False)
    telephone: Mapped[str] = mapped_column(String, nullable=False)
    license_type: Mapped[str] = mapped_column(String, nullable=False)

    # Relationships
    users: Mapped[list["User"]] = relationship("User", back_populates="client")
    # file_uploads: Mapped[list["FileUpload"]] = relationship("FileUpload", back_populates="client")
    # licenses: Mapped[list["License"]] = relationship("License", back_populates="client")
