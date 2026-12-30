from html import escape

GROUND = '#0d1117'
PANEL_LINE = '#30363d'
GRID_LINE = '#21262d'
TEXT = '#e6edf3'
SOFT = '#9198a1'
WIDE = 842
HALF = 419
PHONE = 390
LEVELS = ['#161b22', '#0e4429', '#006d32', '#26a641', '#39d353']
GREEN = LEVELS[4]
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

SHARED_STYLE = f'''
text {{ font-family: {SANS}; white-space: pre; }}
.mono {{ font-family: {MONO}; }}
.cursor {{ animation: blink 1.1s steps(1) infinite; }}
.appear {{ animation: appear 0.4s ease-out both; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
@keyframes appear {{ from {{ opacity: 0; }} }}
'''


def text(content, x, y, size=15, color=TEXT, weight=400, anchor='start', font='sans'):
    return f'<text class="{font}" x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(content)}</text>'


def lines_of_text(lines, x, y, size, line_height, color=SOFT):
    return ''.join(text(line, x, y + index * line_height, size, color) for index, line in enumerate(lines))


def figure(value, label, x, y, size=26, label_size=13):
    return text(value, x, y, size, TEXT, 600) + text(label, x, y + label_size + 7, label_size, SOFT)


def prompt(command, x, y, size=15):
    path = 'umair@github:~$ '
    character_width = size * 0.602
    cursor_x = x + (len(path) + len(command)) * character_width + 6
    return (
        f'<text class="mono" x="{x}" y="{y}" font-size="{size}"><tspan fill="{GREEN}">{path}</tspan><tspan fill="{TEXT}">{escape(command)}</tspan></text>'
        f'<rect class="cursor" x="{cursor_x:.1f}" y="{y - size * 0.86:.1f}" width="{size * 0.56:.1f}" height="{size * 1.1:.1f}" fill="{GREEN}"/>'
    )


def panel(width, height, body, style='', label='', space_below=0):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height + space_below}" viewBox="0 0 {width} {height + space_below}" role="img" aria-label="{escape(label)}">
<style>{SHARED_STYLE}{style}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}</style>
<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="{GROUND}" stroke="{PANEL_LINE}"/>
{body}
</svg>
'''
