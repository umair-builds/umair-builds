from drawing import LEVELS, PANEL_LINE, SOFT, TEXT, panel, text
from tool_icons import icon

CONTACTS = [
    {'file': 'linkedin', 'icon': 'linkedin', 'name': 'LinkedIn', 'address': 'linkedin.com/in/umairtech'},
    {'file': 'email', 'icon': 'mail', 'name': 'Email', 'address': 'contact.umairsajid@gmail.com'},
]


def draw_contact(contact, width):
    body = (
        f'<rect x="22.5" y="22.5" width="47" height="47" rx="10" fill="{LEVELS[0]}" stroke="{PANEL_LINE}"/>'
        + icon(contact['icon'], 34, 34, 24)
        + text(contact['name'], 86, 41, 14, SOFT) + text(contact['address'], 86, 64, 17, TEXT, 600)
    )
    return panel(width, 92, body, label=f"{contact['name']}: {contact['address']}", space_below=6)
