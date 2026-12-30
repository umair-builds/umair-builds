import json
from pathlib import Path

from activity import draw_activity, draw_activity_phone
from hero import draw_hero, draw_hero_phone

SOURCE = Path(__file__).parent
ASSETS = SOURCE.parent / 'assets'
PROFILE = {'name': 'Umair Sajid', 'place': 'Lahore, Pakistan', 'since': 'April 2023'}


def draw_all(activity):
    profile, days = {**PROFILE, 'repos': activity['repos']}, activity['days']
    return {
        'hero': draw_hero(profile),
        'hero-phone': draw_hero_phone(profile),
        'activity': draw_activity(days),
        'activity-phone': draw_activity_phone(days),
    }


def main():
    activity = json.loads((SOURCE / 'activity.json').read_text())
    ASSETS.mkdir(parents=True, exist_ok=True)
    for name, picture in draw_all(activity).items():
        (ASSETS / f'{name}.svg').write_text(picture)
        print(f'{name}.svg', f'{len(picture) / 1024:.0f} KB')


main()
