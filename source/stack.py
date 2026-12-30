from drawing import LEVELS, PANEL_LINE, PHONE, TEXT, WIDE, panel, text
from tool_icons import NAMES, icon

STACK = {
    'Code': ['javascript', 'typescript', 'python', 'cplusplus', 'dotnet', 'git'],
    'Frontend': ['react', 'nextdotjs', 'redux', 'tailwindcss', 'gradio', 'vercel'],
    'Backend': ['rubyonrails', 'nodedotjs', 'express', 'fastapi', 'flask', 'mongodb'],
    'AI': ['pytorch', 'tensorflow', 'mediapipe', 'huggingface', 'ollama', 'jupyter'],
}
LABEL = 'Tech stack. ' + ' '.join(f"{group}: {', '.join(NAMES[slug] for slug in slugs)}." for group, slugs in STACK.items())


def tool(slug, x, y):
    return (
        f'<rect x="{x + 0.5}" y="{y + 0.5}" width="37" height="37" rx="8" fill="{LEVELS[0]}" stroke="{PANEL_LINE}"/>'
        f'{icon(slug, x + 9, y + 9, 20)}{text(NAMES[slug], x + 50, y + 24.5, 15, TEXT)}'
    )


def tool_group(group, slugs, x, y):
    return text(group, x, y, 15, TEXT, 600) + ''.join(tool(slug, x, y + 18 + index * 48) for index, slug in enumerate(slugs))


def draw_stack():
    parts = [tool_group(group, slugs, 30 + index * 203, 44) for index, (group, slugs) in enumerate(STACK.items())]
    dividers = ''.join(f'<path d="M{index * 203 + 10.5} 30v310" stroke="{PANEL_LINE}"/>' for index in (1, 2, 3))
    return panel(WIDE, 370, ''.join(parts) + dividers, label=LABEL)


def draw_stack_phone():
    parts = [tool_group(group, slugs, 20 + index % 2 * 184, 42 + index // 2 * 340) for index, (group, slugs) in enumerate(STACK.items())]
    dividers = f'<path d="M188.5 28v310M188.5 368v310M20 353h350" stroke="{PANEL_LINE}"/>'
    return panel(PHONE, 706, ''.join(parts) + dividers, label=LABEL)
