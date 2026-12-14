from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models import (
    Event, Announcement, Sponsor, AlumniStory, PhotoWallItem, SchoolPartnershipRequest
)

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def index():
    announcements = Announcement.query.order_by(Announcement.is_pinned.desc(), Announcement.created_at.desc()).all()
    featured_events = Event.query.order_by(Event.event_date.asc()).limit(3).all()
    sponsors = Sponsor.query.all()
    photos = PhotoWallItem.query.order_by(PhotoWallItem.created_at.desc()).all()
    return render_template(
        'public/index.html',
        announcements=announcements,
        featured_events=featured_events,
        sponsors=sponsors,
        photos=photos
    )

@public_bp.route('/events')
def events():
    selected_city = request.args.get('city', 'All')
    query = Event.query.order_by(Event.event_date.asc())
    if selected_city != 'All':
        query = query.filter_by(city=selected_city)
    all_events = query.all()
    cities = ['All', 'Raleigh', 'Cary', 'Durham', 'Chapel Hill']
    return render_template('public/events.html', events=all_events, cities=cities, selected_city=selected_city)

@public_bp.route('/community')
def community():
    sponsors = Sponsor.query.all()
    alumni = AlumniStory.query.all()
    photos = PhotoWallItem.query.order_by(PhotoWallItem.created_at.desc()).all()
    return render_template('public/community.html', sponsors=sponsors, alumni=alumni, photos=photos)

@public_bp.route('/partnerships', methods=['GET', 'POST'])
def partnerships():
    if request.method == 'POST':
        new_request = SchoolPartnershipRequest(
            school_name=request.form.get('school_name'),
            district=request.form.get('district'),
            contact_name=request.form.get('contact_name'),
            contact_email=request.form.get('contact_email'),
            partnership_type=request.form.get('partnership_type'),
            notes=request.form.get('notes')
        )
        new_request.save()
        flash('Thank you! Your school partnership inquiry has been submitted to the NorthSouth Triangle team.', 'success')
        return redirect(url_for('public.partnerships'))
    return render_template('public/partnership.html')
