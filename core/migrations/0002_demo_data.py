from django.db import migrations

def create_demo_data(apps, schema_editor):
    HomeSection = apps.get_model('core', 'HomeSection')
    Service = apps.get_model('core', 'Service')
    ProgramPillar = apps.get_model('core', 'ProgramPillar')

    HomeSection.objects.create(
        title='AI Talent & Workforce Readiness',
        subtitle='Bridging the AI skills gap with transformative learning experiences.',
        content_html='<p>We partner with colleges and companies to design hands-on AI programs that move learners from theory to real-world projects and careers.</p>',
        background_image_url='/static/img/hero-clean.jpg',
        section_type='HERO',
        order=1,
        is_active=True,
    )

    HomeSection.objects.create(
        title='Real-World Learning Experiences',
        subtitle='Guided projects, mentorship, and domain-focused tracks.',
        content_html='<p>Learners work on curated projects in domains such as finance, healthcare, and cybersecurity, building a portfolio that employers value.</p>',
        background_image_url='/static/img/section-learning.jpg',
        section_type='INFO',
        order=2,
        is_active=True,
    )

    HomeSection.objects.create(
        title='Programs for Students, Professionals, and Teams',
        subtitle='Flexible formats to suit academic calendars and working schedules.',
        content_html='<p>Run semester-long campus programs, weekend cohorts for professionals, or customised academies for enterprise teams.</p>',
        background_image_url='/static/img/section-programs.jpg',
        section_type='INFO',
        order=3,
        is_active=True,
    )

    HomeSection.objects.create(
        title='Talk to Us About Your AI Roadmap',
        subtitle='Co-design skilling journeys that match your institution or team goals.',
        content_html='<p>Whether you are starting from scratch or scaling existing initiatives, we help you plan programs, assessments, and outcome tracking.</p>',
        background_image_url='/static/img/section-contact.jpg',
        section_type='CTA',
        order=4,
        is_active=True,
    )

    Service.objects.create(
        title='Student AI Bootcamps',
        slug='student-ai-bootcamps',
        short_description='Short, intensive AI programs for undergraduate and postgraduate students.',
        body='<p>Structured bootcamps that cover Python, data handling, machine learning, and mini capstone projects. Ideal for colleges looking to enhance their AI offerings.</p>',
        image_url='/static/img/service-students.jpg',
        website_url='https://example.com/student-bootcamps',
        order=1,
        is_active=True,
    )

    Service.objects.create(
        title='Working Professional Cohorts',
        slug='working-professional-cohorts',
        short_description='Evening and weekend cohorts for engineers, analysts, and domain experts.',
        body='<p>Designed so working professionals can upskill without leaving their jobs. Includes live classes, labs, and mentor feedback.</p>',
        image_url='/static/img/service-professionals.jpg',
        website_url='https://example.com/pro-cohorts',
        order=2,
        is_active=True,
    )

    Service.objects.create(
        title='Corporate AI Academy',
        slug='corporate-ai-academy',
        short_description='Custom AI learning paths aligned with your business priorities.',
        body='<p>We work with L&D and technology leaders to map skills, define journeys, and launch AI academies with measurable outcomes.</p>',
        image_url='/static/img/service-corporate.jpg',
        website_url='https://example.com/corporate-academy',
        order=3,
        is_active=True,
    )

    ProgramPillar.objects.create(
        title='Curriculum & Content Design',
        slug='curriculum-content-design',
        short_description='Modular curriculum mapped to AI roles and skill levels.',
        body='<p>We maintain a continuously updated curriculum covering foundations, tools, and applied AI projects.</p>',
        image_url='/static/img/pillar-curriculum.jpg',
        order=1,
        is_active=True,
    )

    ProgramPillar.objects.create(
        title='Industry Mentor Network',
        slug='industry-mentor-network',
        short_description='Mentors from industry guide projects and reviews.',
        body='<p>Mentors bring current practices from the field, helping learners understand expectations and standards.</p>',
        image_url='/static/img/pillar-mentors.jpg',
        order=2,
        is_active=True,
    )

    ProgramPillar.objects.create(
        title='Career & Placement Cell',
        slug='career-placement-cell',
        short_description='Support for internships, projects, and full-time roles.',
        body='<p>Portfolios, mock interviews, and access to hiring partners looking for AI-ready talent.</p>',
        image_url='/static/img/pillar-career.jpg',
        order=3,
        is_active=True,
    )

    ProgramPillar.objects.create(
        title='Program Operations & Analytics',
        slug='program-operations-analytics',
        short_description='Cohort operations, tracking, and reporting.',
        body='<p>We handle communication, progress tracking, and reporting so program owners have visibility on outcomes.</p>',
        image_url='/static/img/pillar-operations.jpg',
        order=4,
        is_active=True,
    )

def reverse_demo_data(apps, schema_editor):
    HomeSection = apps.get_model('core', 'HomeSection')
    Service = apps.get_model('core', 'Service')
    ProgramPillar = apps.get_model('core', 'ProgramPillar')
    HomeSection.objects.all().delete()
    Service.objects.all().delete()
    ProgramPillar.objects.all().delete()

class Migration(migrations.Migration):

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_demo_data, reverse_demo_data),
    ]
