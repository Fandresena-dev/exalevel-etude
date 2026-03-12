from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.types import DateTime
import datetime
from app.util.database import Base

class User(Base):
    __tablename__ = "t_user"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    firstname: Mapped[str | None] = mapped_column(String, nullable=True)
    lastname: Mapped[str] = mapped_column(String, nullable=False)
    type: Mapped[str] = mapped_column(String, nullable=False)
    passwd: Mapped[str] = mapped_column(String, nullable=False)
    telephone: Mapped[str] = mapped_column(String, nullable=False)
    passwd_new_token: Mapped[str | None] = mapped_column(String, nullable=True)
    salt: Mapped[str] = mapped_column(String, nullable=False)
    last_login: Mapped[datetime.datetime] = mapped_column(DateTime, nullable=False)
    client_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("t_client.id"))

    # Relationship
    client: Mapped["Client"] = relationship("Client", back_populates="users")
