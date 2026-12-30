from datetime import date

from drawing import GREEN, LEVELS, PANEL_LINE, PHONE, SOFT, TEXT, WIDE, figure, panel, text

STYLE = '''
.column, .row { transform-box: fill-box; animation: 0.6s cubic-bezier(0.2, 0.9, 0.3, 1) both; }
.column { transform-origin: 50% 100%; animation-name: grow-up; }
.row { transform-origin: 0 50%; animation-name: grow-right; }
@keyframes grow-up { from { transform: scaleY(0); } }
@keyframes grow-right { from { transform: scaleX(0); } }
'''
WEEKDAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']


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


def month_totals(days):
    totals = {}
    for day in days:
        month = day['date'][:7]
        totals[month] = totals.get(month, 0) + day['count']
    return [(f"{date.fromisoformat(f'{month}-01'):%b}", count) for month, count in totals.items()]


def weekday_totals(days):
    counts = [0] * 7
    for day in days:
        counts[date.fromisoformat(day['date']).weekday()] += day['count']
    return list(zip(WEEKDAYS, counts))


def busiest(totals):
    return max(1, *(count for _, count in totals))


def month_column(name, count, center, y, width, height, is_busiest, delay_seconds):
    label = text(name, center, y + 23, 12, SOFT, anchor='middle')
    if not count:
        return label
    left, radius = center - width / 2, 3
    outline = f'M{left:.1f} {y}v{-(height - radius):.1f}q0 {-radius} {radius} {-radius}h{width - 2 * radius}q{radius} 0 {radius} {radius}v{height - radius:.1f}z'
    column = f'<path class="column" style="animation-delay:{delay_seconds:.2f}s" fill="{GREEN if is_busiest else LEVELS[3]}" d="{outline}"/>'
    return label + column + text(str(count), center, y - height - 7, 12, TEXT if is_busiest else SOFT, 600 if is_busiest else 400, 'middle')


def month_chart(days, x, y, width, height, column_width):
    totals = month_totals(days)
    most, pitch = busiest(totals), width / len(totals)
    columns = ''.join(
        month_column(name, count, x + (index + 0.5) * pitch, y, column_width, max(4, count / most * height), count == most, 0.2 + index * 0.04)
        for index, (name, count) in enumerate(totals)
    )
    return text('By month', x, y - height - 28, 13, TEXT, 600) + f'<path d="M{x} {y + 0.5}h{width}" stroke="{PANEL_LINE}"/>' + columns


def weekday_chart(days, x, y, width, line_height):
    totals = weekday_totals(days)
    most = busiest(totals)
    rows = [text('By day of the week', x, y, 13, TEXT, 600)]
    for index, (name, count) in enumerate(totals):
        is_busiest, row_y, bar_width = count == most, y + 28 + index * line_height, max(4, count / most * width)
        rows.append(text(name, x, row_y, 12, SOFT) + text(str(count), x + 48 + bar_width, row_y, 12, TEXT if is_busiest else SOFT, 600 if is_busiest else 400))
        if count:
            rows.append(f'<path class="row" style="animation-delay:{0.3 + index * 0.06:.2f}s" fill="{GREEN if is_busiest else LEVELS[3]}" d="M{x + 38} {row_y - 10}h{bar_width - 3:.1f}q3 0 3 3v6q0 3 -3 3H{x + 38}z"/>')
    return ''.join(rows)


def activity_label(days):
    details = ', '.join(f'{value} {name}' for value, name in highlights(days))
    return f'GitHub activity. {total(days)} contributions in the last year, {details}.'


def draw_activity(days):
    body = text(f'{total(days):,}', 29, 66, 44, TEXT, 700) + text('contributions in the last year', 30, 92, 15, SOFT)
    for index, (value, name) in enumerate(highlights(days)):
        left = 448 + index * 128
        body += f'<path d="M{left - 20} 38v54" stroke="{PANEL_LINE}"/>' + figure(value, name, left, 64, 22)
    body += month_chart(days, 30, 274, 490, 110, 24) + f'<path d="M548 122v176" stroke="{PANEL_LINE}"/>' + weekday_chart(days, 576, 136, 170, 22)
    return panel(WIDE, 322, body, STYLE, activity_label(days))


def draw_activity_phone(days):
    body = text(f'{total(days):,}', 19, 60, 44, TEXT, 700) + text('contributions in the last year', 20, 86, 16, SOFT)
    for index, (value, name) in enumerate(highlights(days)):
        body += figure(value, name, 20 + index * 122, 132, 22, 14)
    body += month_chart(days, 20, 330, 350, 110, 18) + weekday_chart(days, 20, 392, 270, 24)
    return panel(PHONE, 586, body, STYLE, activity_label(days))
