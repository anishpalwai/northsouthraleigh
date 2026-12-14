from datetime import date
from app.models import Role, Event, Announcement, Sponsor, AlumniStory, PhotoWallItem

class DatabaseSeeder:
    """Seeds initial roles and Triangle Area public content on first launch."""

    @classmethod
    def run(cls):
        cls._seed_roles()
        if Event.query.count() == 0:
            cls._seed_public_data()

    @staticmethod
    def _seed_roles():
        default_roles = {
            'admin': 'Regional Coordinator & Full System Administrator',
            'parent': 'Parent & Competitor Portal Access',
            'volunteer': 'Event Proctor, Check-in & Operations Staff'
        }
        for name, desc in default_roles.items():
            if not Role.query.filter_by(name=name).first():
                Role(name=name, description=desc).save()

    @staticmethod
    def _seed_public_data():
        Announcement(
            title='Triangle Chapter Expansion: Spring 2027 Registration Opening Soon!',
            body='Following our successful national event in Raleigh, we are expanding regional contests across Wake, Durham, and Orange counties.',
            badge_text='Major Update',
            is_pinned=True
        ).save()

        Announcement(
            title='Call for Triangle High School & College Volunteers',
            body='Earn verified non-profit volunteer hours by helping proctor Math, Spelling, and Science Bees.',
            badge_text='Volunteers Needed'
        ).save()

        Event(
            title='Raleigh Regional Math & Spelling Bee',
            category='Regional Contest',
            event_date=date(2027, 3, 14),
            time_range='8:30 AM - 4:00 PM',
            location_name='NC State Centennial Campus - Hunt Library Wing',
            city='Raleigh',
            description='Annual regional qualifier for Grades 1-8. Top scorers advance to the NorthSouth National Finals.',
            is_featured=True
        ).save()

        Event(
            title='Cary / Morrisville STEM & Vocabulary Prep Workshop',
            category='Workshop',
            event_date=date(2027, 2, 6),
            time_range='10:00 AM - 12:30 PM',
            location_name='Panther Creek High School Auditorium',
            city='Cary',
            description='Free parent and student orientation led by past NorthSouth national finalists and regional coordinators.'
        ).save()

        Event(
            title='Durham & Chapel Hill Community Charity Spelling Showcase',
            category='Fundraiser',
            event_date=date(2027, 4, 18),
            time_range='1:00 PM - 4:30 PM',
            location_name='Duke University - Perkins Library Plaza',
            city='Durham',
            description='Proceeds fund college scholarships for underprivileged students in India and the local Triangle community.'
        ).save()

        Sponsor(
            name='Research Triangle STEM Partners',
            tier='Platinum',
            website_url='https://www.northsouth.org',
            description='Supporting youth academic excellence and scholarship access across Wake & Durham counties.',
            logo_placeholder='RTSP'
        ).save()

        Sponsor(
            name='Cary Learning & Robotics Academy',
            tier='Gold',
            website_url='https://www.northsouth.org',
            description='Providing study resources and workshop spaces for Triangle competitors.',
            logo_placeholder='CLRA'
        ).save()

        AlumniStory(
            full_name='Ananya Sharma',
            graduation_info="Duke University '26 | NorthSouth National Math Bee Finalist",
            quote='Competing in NorthSouth taught me how to stay calm under pressure and gave me a lifelong community of peers in the Triangle.',
            achievement='Now serves as a Triangle Regional Youth Lead'
        ).save()

        AlumniStory(
            full_name='Rohan Patel',
            graduation_info="UNC Chapel Hill '25 | NorthSouth Geography & Science Alum",
            quote='Volunteering at the Raleigh competitions is my favorite way to give back to the exact program that sparked my love for science.',
            achievement='80+ Verified Volunteer Hours'
        ).save()

        PhotoWallItem(
            caption='Raleigh National Finals Opening Ceremony',
            event_tag='Raleigh Nationals',
            image_url='https://placehold.co/600x400/347463/white?text=Raleigh+Finals+Opening'
        ).save()

        PhotoWallItem(
            caption='Triangle Student Volunteers at Check-In',
            event_tag='Volunteer Crew',
            image_url='https://placehold.co/600x400/113b31/white?text=Triangle+Volunteers'
        ).save()

        PhotoWallItem(
            caption='Math Bee Winners Celebration',
            event_tag='Awards Ceremony',
            image_url='https://placehold.co/600x400/ef8450/white?text=Math+Bee+Winners'
        ).save()

        PhotoWallItem(
            caption='Spelling Bee Finals Stage',
            event_tag='Spelling Bee',
            image_url='https://placehold.co/600x400/347463/white?text=Spelling+Bee+Stage'
        ).save()

        PhotoWallItem(
            caption='STEM & Science Prep Workshop in Cary',
            event_tag='Prep Workshop',
            image_url='https://placehold.co/600x400/113b31/white?text=Cary+STEM+Workshop'
        ).save()

        PhotoWallItem(
            caption='NC State Campus Check-In Squad',
            event_tag='Team Raleigh',
            image_url='https://placehold.co/600x400/ef8450/white?text=NC+State+Event+Team'
        ).save()
