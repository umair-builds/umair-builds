from pathlib import Path

from drawing import LEVELS, PANEL_LINE, PHONE, SOFT, TEXT, WIDE, lines_of_text, panel, prompt, text

PORTRAIT = (Path(__file__).parent / 'portrait.txt').read_text().split()
STYLE = '.column { animation: appear 0.5s ease-out both; }'
LABEL = 'Umair Sajid, software engineer in Lahore, Pakistan. Builds AI apps and web apps.'


def facts(profile):
    return [
        ('Role', 'Software Engineer'),
        ('Based in', profile['place']),
        ('Studied', 'Computer Science, UET'),
        ('Public repos', str(profile['repos'])),
        ('On GitHub since', profile['since']),
        ('Writes', 'JavaScript, TypeScript, Python, C++, C#'),
    ]


def portrait_column(index):
    squares = {}
    for row, levels in enumerate(PORTRAIT):
        if levels[index] != '0':
            squares.setdefault(int(levels[index]), []).append(f'M{index * 4} {row * 4}h3.2v3.2h-3.2z')
    paths = ''.join(f'<path fill="{LEVELS[level]}" d="{"".join(parts)}"/>' for level, parts in sorted(squares.items()))
    return f'<g class="column" style="animation-delay:{0.3 + index * 0.018:.2f}s">{paths}</g>'


def portrait(x, y, width):
    scale = width / (len(PORTRAIT[0]) * 4)
    height = len(PORTRAIT) * 4 * scale
    columns = ''.join(portrait_column(index) for index in range(len(PORTRAIT[0])))
    return (
        f'<clipPath id="frame"><rect x="{x}" y="{y}" width="{width}" height="{height:.1f}" rx="10"/></clipPath>'
        f'<g clip-path="url(#frame)"><rect x="{x}" y="{y}" width="{width}" height="{height:.1f}" fill="{LEVELS[0]}"/>'
        f'<g transform="translate({x} {y}) scale({scale:.4f})">{columns}</g></g>'
        f'<rect x="{x}" y="{y}" width="{width}" height="{height:.1f}" rx="10" fill="none" stroke="{PANEL_LINE}"/>'
    )


def fact_grid(profile, x, y):
    cells = []
    for index, (name, value) in enumerate(facts(profile)):
        row, column = divmod(index, 3)
        left, top = x + column * 202, y + row * 54
        cells.append(text(name, left, top, 13, SOFT) + text(value, left, top + 21, 15, TEXT, 500))
    return ''.join(cells)


def fact_list(profile, left, right, y):
    return ''.join(
        text(name, left, y + index * 30, 15, SOFT) + text(value, right, y + index * 30, 15, TEXT, 500, 'end')
        for index, (name, value) in enumerate(facts(profile))
    )


def draw_hero(profile):
    body = prompt('whoami', 30, 50, 14) + text(profile['name'], 29, 100, 42, TEXT, 700) + text('I build AI apps and web apps.', 30, 134, 18, SOFT)
    body += f'<path d="M30 160H602" stroke="{PANEL_LINE}"/>' + fact_grid(profile, 30, 188) + portrait(636, 30, 178)
    return panel(WIDE, 290, body, STYLE, LABEL)


def draw_hero_phone(profile):
    body = portrait(20, 20, 116) + text(profile['name'], 154, 62, 32, TEXT, 700) + lines_of_text(['I build AI apps', 'and web apps.'], 155, 92, 18, 25)
    body += f'<path d="M20 166H370" stroke="{PANEL_LINE}"/>' + fact_list(profile, 20, 370, 198)
    return panel(PHONE, 370, body, STYLE, LABEL)
