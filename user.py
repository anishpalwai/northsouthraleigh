from flask import session
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db
from app.models.base import BaseModel

user_roles = db.Table(
    'user_roles',
    db.Column('user_id', db.Integer, db.ForeignKey('users.id'), primary_key=True),
    db.Column('role_id', db.Integer, db.ForeignKey('roles.id'), primary_key=True)
)

class Role(BaseModel):
    __tablename__ = 'roles'
    name = db.Column(db.String(50), unique=True, nullable=False)  # admin, parent, volunteer
    description = db.Column(db.String(200))

class User(UserMixin, BaseModel):
    __tablename__ = 'users'
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    full_name = db.Column(db.String(120), nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    zip_code = db.Column(db.String(10))

    roles = db.relationship('Role', secondary=user_roles, backref='users', lazy='subquery')

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

    @property
    def role_names(self) -> list[str]:
        return [r.name for r in self.roles]

    @property
    def active_role(self) -> str:
        current = session.get('active_role')
        if current and current in self.role_names:
            return current
        for priority in ['admin', 'volunteer', 'parent']:
            if priority in self.role_names:
                session['active_role'] = priority
                return priority
        return 'guest'

    def switch_role(self, target_role: str) -> bool:
        if target_role in self.role_names:
            session['active_role'] = target_role
            return True
        return False
