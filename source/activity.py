from datetime import date

from drawing import GREEN, GRID_LINE, LEVELS, PANEL_LINE, PHONE, SOFT, TEXT, WIDE, figure, panel, text

STYLE = '''
.bar { transform-box: fill-box; transform-origin: 50% 100%; animation: grow 0.6s cubic-bezier(0.2, 0.9, 0.3, 1) both; }
.week { animation: appear 0.4s ease-out both; }
@keyframes grow { from { transform: scaleY(0); } }
'''
AXIS_STEPS = [1, 2, 5, 10, 20, 50, 100, 200, 500]
HEADROOM = 1.07


def longest_streak(days):
    longest = current = 0
    for day in days:
        current = current + 1 if day['count'] else 0
        longest = max(longest, current)
    return longest


def highlights(days):
    streak = longest_streak(days)
    best = max(days, key=lambda day: day['count'])
    best_date = date.fromisoformat(best['date'])
    return [
        (str(sum(1 for day in days if day['count'])), 'active days'),
        (f"{streak} day{'' if streak == 1 else 's'}", 'longest streak'),
        (str(best['count']), f'best day, {best_date.day} {best_date:%b}'),
    ]


def total(days):
    return sum(day['count'] for day in days)


def weeks_of(days):
    first_weekday = date.fromisoformat(days[0]['date']).isoweekday() % 7
    padded = [None] * first_weekday + days
    return [padded[start:start + 7] for start in range(0, len(padded), 7)]


def week_total(week):
    return sum(day['count'] for day in week if day)


def busiest_week(weeks):
    return max(1, *(week_total(week) for week in weeks))


def axis_ticks(busiest):
    step = max((step for step in AXIS_STEPS if step * 2 <= busiest), default=1)
    return range(0, busiest + 1, step)


def axis(weeks, x, y, pitch, height):
    busiest, width = busiest_week(weeks), len(weeks) * pitch - 3
    lines = []
    for tick in axis_ticks(busiest):
        line_y = round(y - tick / (busiest * HEADROOM) * height) + 0.5
        lines.append(f'<path d="M{x} {line_y}h{width:.1f}" stroke="{PANEL_LINE if tick == 0 else GRID_LINE}"/>')
        lines.append(text(str(tick), x - 10, line_y + 4, 11, SOFT, anchor='end'))
    return ''.join(lines)


def bar(x, y, width, height, color, delay_seconds):
    radius = min(3, width / 2, height)
    outline = f'M{x:.1f} {y}v{-(height - radius):.1f}q0 {-radius} {radius} {-radius}h{width - 2 * radius:.1f}q{radius} 0 {radius} {radius}v{height - radius:.1f}z'
    return f'<path class="bar" style="animation-delay:{delay_seconds:.2f}s" fill="{color}" d="{outline}"/>'


def weekly_bars(weeks, x, y, pitch, height, gap):
    busiest = busiest_week(weeks)
    bars = []
    for index, week in enumerate(weeks):
        count = week_total(week)
        if not count:
            continue
        bar_height = count / (busiest * HEADROOM) * height
        left = x + index * pitch
        bars.append(bar(left, y, pitch - gap, bar_height, GREEN if count == busiest else LEVELS[3], 0.2 + index * 0.012))
        if count == busiest:
            bars.append(text(str(count), left + (pitch - gap) / 2, y - bar_height - 7, 12, TEXT, 600, 'middle'))
    return ''.join(bars)


def calendar(weeks, x, y, pitch, gap):
    size = pitch - gap
    columns = []
    for index, week in enumerate(weeks):
        squares = ''.join(
            f'<rect x="{x + index * pitch:.1f}" y="{y + weekday * pitch:.1f}" width="{size:.1f}" height="{size:.1f}" rx="{size / 5:.1f}" fill="{LEVELS[day["level"]]}"/>'
            for weekday, day in enumerate(week) if day
        )
        columns.append(f'<g class="week" style="animation-delay:{0.2 + index * 0.012:.2f}s">{squares}</g>')
    return ''.join(columns)


def month_names(weeks, x, y, pitch, size, every=1):
    names = []
    for index, week in enumerate(weeks[:-1]):
        first = next((date.fromisoformat(day['date']) for day in week if day and day['date'].endswith('-01')), None)
        if first and (first.month - 1) % every == 0:
            names.append(text(f'{first:%b}', x + index * pitch, y, size, SOFT))
    return ''.join(names)


def weekday_names(x, y, pitch):
    return ''.join(text(name, x, y + weekday * pitch + pitch * 0.72, 11, SOFT, anchor='end') for weekday, name in ((1, 'Mon'), (3, 'Wed'), (5, 'Fri')))


def level_key(right, y, size=11):
    pitch = size + 3
    left = right - 34 - 5 * pitch
    squares = ''.join(f'<rect x="{left + index * pitch}" y="{y - size + 1}" width="{size}" height="{size}" rx="2" fill="{color}"/>' for index, color in enumerate(LEVELS))
    return text('Less', left - 8, y, 12, SOFT, anchor='end') + squares + text('More', right, y, 12, SOFT, anchor='end')


def activity_label(days):
    details = ', '.join(f'{value} {name}' for value, name in highlights(days))
    return f'GitHub activity. {total(days)} contributions in the last year, {details}.'


def draw_activity(days):
    weeks, x, pitch, gap = weeks_of(days), 62, 14.2, 3
    body = text(f'{total(days):,}', 29, 66, 44, TEXT, 700) + text('contributions in the last year', 30, 92, 15, SOFT)
    for index, (value, name) in enumerate(highlights(days)):
        left = 448 + index * 128
        body += f'<path d="M{left - 20} 38v54" stroke="{PANEL_LINE}"/>' + figure(value, name, left, 64, 22)
    body += text('Per week', 30, 134, 13, TEXT, 600) + axis(weeks, x, 262, pitch, 112) + weekly_bars(weeks, x, 262, pitch, 112, gap)
    body += month_names(weeks, x, 284, pitch, 12) + weekday_names(x - 10, 298, pitch) + calendar(weeks, x, 298, pitch, gap)
    body += text('Each square is one day', x, 424, 12, SOFT) + level_key(812, 424)
    return panel(WIDE, 446, body, STYLE, activity_label(days))


def draw_activity_phone(days):
    weeks, x, pitch, gap = weeks_of(days), 36, 6.35, 1.2
    body = text(f'{total(days):,}', 19, 60, 44, TEXT, 700) + text('contributions in the last year', 20, 86, 16, SOFT)
    for index, (value, name) in enumerate(highlights(days)):
        body += figure(value, name, 20 + index * 122, 132, 22, 14)
    body += text('Per week', 20, 190, 14, TEXT, 600) + axis(weeks, x, 306, pitch, 100) + weekly_bars(weeks, x, 306, pitch, 100, gap)
    body += month_names(weeks, x, 327, pitch, 13, 2) + calendar(weeks, x, 340, pitch, gap)
    body += text('Each square is one day', 20, 412, 13, SOFT) + level_key(372, 412)
    return panel(PHONE, 434, body, STYLE, activity_label(days))
