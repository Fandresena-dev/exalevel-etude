from sqlalchemy import Column, Integer, String, Date, Boolean, ForeignKey
from app.util.database import Base
from sqlalchemy.orm import relationship
from sqlalchemy.sql.expression import null
from sqlalchemy.orm import Mapped, mapped_column, relationship

from typing import List
class License(Base):
    __tablename__ = "t_license"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    max_users: Mapped[int] = mapped_column(Integer, nullable=False)
    duration: Mapped[int] = mapped_column(Integer, nullable=False)
    date_start: Mapped[Date] = mapped_column(Date, nullable=False)
    date_expiration: Mapped[Date] = mapped_column(Date, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    client_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("t_client.id"))
    #client: Mapped["Client"] = relationship("Client", back_populates="licenses")

    details: Mapped[List["LicenseDetail"]] = relationship(
        "LicenseDetail", back_populates="license", cascade="all, delete-orphan"
    )


class LicenseDetail(Base):
    __tablename__ = "t_license_detail"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    license_id: Mapped[int] = mapped_column(Integer, ForeignKey("t_license.id"))
    license_token: Mapped[str] = mapped_column(String, nullable=False)
    license_token_value: Mapped[bool] = mapped_column(Boolean, nullable=False)

    license: Mapped["License"] = relationship("License", back_populates="details")
