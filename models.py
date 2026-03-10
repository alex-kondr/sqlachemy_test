from typing import Optional

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean
from sqlalchemy.orm import Mapped, mapped_column, declarative_base


Base = declarative_base()
db = SQLAlchemy(model_class=Base, engine_options=dict(echo=True))


class Contact(db.Model):
    __tablename__ = "contacts"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, unique=True)
    first_name: Mapped[str] = mapped_column(String(20))
    last_name: Mapped[Optional[str]] = mapped_column(String(30), nullable=True, default=None)
    email: Mapped[Optional[str]] = mapped_column(String(255), unique=True, nullable=True, default=None)
    city: Mapped[Optional[str]] = mapped_column(String(255), nullable=True, default=None)
    phone: Mapped[str] = mapped_column(String(18), unique=True)
    active: Mapped[bool] = mapped_column(Boolean(), default=True)
    address: Mapped[Optional[str]] = mapped_column(String(255), nullable=True, default=None)
