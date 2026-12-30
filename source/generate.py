import json
from pathlib import Path

from activity import draw_activity, draw_activity_phone
from connect import CONTACTS, draw_contact
from drawing import HALF, PHONE
from hero import draw_hero, draw_hero_phone
from projects import PROJECTS, QUIETCARE, draw_project, draw_project_phone, draw_quietcare
from stack import draw_stack, draw_stack_phone

SOURCE = Path(__file__).parent
ASSETS = SOURCE.parent / 'assets'
PROFILE = {'name': 'Umair Sajid', 'place': 'Lahore, Pakistan', 'since': 'April 2023'}


def draw_all(activity):
    profile, days = {**PROFILE, 'repos': activity['repos']}, activity['days']
    pictures = {
        'hero': draw_hero(profile),
        'hero-phone': draw_hero_phone(profile),
        'quietcare': draw_quietcare(),
        'stack': draw_stack(),
        'stack-phone': draw_stack_phone(),
        'activity': draw_activity(days),
        'activity-phone': draw_activity_phone(days),
    }
    pictures |= {project['file']: draw_project(project) for project in PROJECTS}
    pictures |= {f"{project['file']}-phone": draw_project_phone(project) for project in [QUIETCARE, *PROJECTS]}
    pictures |= {contact['file']: draw_contact(contact, HALF) for contact in CONTACTS}
    return pictures | {f"{contact['file']}-phone": draw_contact(contact, PHONE) for contact in CONTACTS}


def main():
    activity = json.loads((SOURCE / 'activity.json').read_text())
    ASSETS.mkdir(parents=True, exist_ok=True)
    for name, picture in draw_all(activity).items():
        (ASSETS / f'{name}.svg').write_text(picture)
        print(f'{name}.svg', f'{len(picture) / 1024:.0f} KB')


main()
