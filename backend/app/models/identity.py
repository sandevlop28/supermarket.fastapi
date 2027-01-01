from datetime import datetime, timezone

from sqlalchemy import (
    BigInteger,
    String,
    DateTime,
    ForeignKey,
    Boolean,
    Integer,
    CheckConstraint,
    Text,
    JSON
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Employee(Base):
    __tablename__ = "employees"
    __table_args__ = {"mysql_engine": "InnoDB"}

    id: Mapped[int] = mapped_column(
        BigInteger, primary_key=True, autoincrement=True
    )

    full_name: Mapped[str] = mapped_column(
        String(150), nullable=False
    )

    phone: Mapped[str | None] = mapped_column(
        String(20), nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
        nullable=False
    )


class User(Base):
    __tablename__ = "users"
    __table_args__ = {"mysql_engine": "InnoDB"}

    id: Mapped[int] = mapped_column(
        BigInteger, primary_key=True, autoincrement=True
    )

    employee_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("employees.id", ondelete="RESTRICT"),
        unique=True,
        nullable=False
    )

    username: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(30), nullable=False
    )

    active: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    token_version: Mapped[int] = mapped_column(
        Integer, default=1, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
        nullable=False
    )

class Setting(Base):
    __tablename__ = "settings"

    __table_args__ = (
        CheckConstraint("id = 1", name="ck_settings_singleton"),
        {"mysql_engine": "InnoDB"}
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=False,
        default=1
    )

    store_name: Mapped[str] = mapped_column(
        String(150), nullable=False
    )

    address: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    currency: Mapped[str] = mapped_column(
        String(3), nullable=False
    )

    timezone: Mapped[str] = mapped_column(
        String(64), nullable=False
    )

    expiry_days: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    receipt_prefix: Mapped[str] = mapped_column(
        String(20), nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
        nullable=False
    )


class ActivityLog(Base):
    __tablename__ = "activity_logs"
    __table_args__ = {"mysql_engine": "InnoDB"}

    id: Mapped[int] = mapped_column(
        BigInteger, primary_key=True, autoincrement=True
    )

    actor_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False
    )

    action: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    entity_type: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    entity_id: Mapped[int] = mapped_column(
        BigInteger, nullable=False
    )

    safe_details: Mapped[dict] = mapped_column(
        JSON, nullable=False, default=dict
    )

    occurred_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc).replace(tzinfo=None),
        nullable=False
    )
