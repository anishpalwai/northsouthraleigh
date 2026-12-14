from app.extensions import db
from app.models.base import BaseModel

class Event(BaseModel):
    __tablename__ = 'events'
    title = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # Regional Contest, Workshop, Fundraiser
    event_date = db.Column(db.Date, nullable=False)
    time_range = db.Column(db.String(50), nullable=False)
    location_name = db.Column(db.String(150), nullable=False)
    city = db.Column(db.String(80), default='Raleigh')
    description = db.Column(db.Text, nullable=False)
    registration_url = db.Column(db.String(300), default='https://www.northsouth.org')
    is_featured = db.Column(db.Boolean, default=False)

class Announcement(BaseModel):
    __tablename__ = 'announcements'
    title = db.Column(db.String(150), nullable=False)
    body = db.Column(db.Text, nullable=False)
    badge_text = db.Column(db.String(40), default='Triangle Chapter')
    is_pinned = db.Column(db.Boolean, default=False)

class Sponsor(BaseModel):
    __tablename__ = 'sponsors'
    name = db.Column(db.String(120), nullable=False)
    tier = db.Column(db.String(40), nullable=False)  # Platinum, Gold, Community Partner
    website_url = db.Column(db.String(250))
    description = db.Column(db.String(250))
    logo_placeholder = db.Column(db.String(10))

class AlumniStory(BaseModel):
    __tablename__ = 'alumni_stories'
    full_name = db.Column(db.String(120), nullable=False)
    graduation_info = db.Column(db.String(120), nullable=False)
    quote = db.Column(db.Text, nullable=False)
    achievement = db.Column(db.String(200))

class PhotoWallItem(BaseModel):
    __tablename__ = 'photo_wall'
    caption = db.Column(db.String(200), nullable=False)
    event_tag = db.Column(db.String(100), nullable=False)
    image_url = db.Column(db.String(350), nullable=False)

class SchoolPartnershipRequest(BaseModel):
    __tablename__ = 'school_partnerships'
    school_name = db.Column(db.String(150), nullable=False)
    district = db.Column(db.String(100), nullable=False)
    contact_name = db.Column(db.String(120), nullable=False)
    contact_email = db.Column(db.String(120), nullable=False)
    partnership_type = db.Column(db.String(80), nullable=False)
    notes = db.Column(db.Text)
    status = db.Column(db.String(30), default='Pending')
