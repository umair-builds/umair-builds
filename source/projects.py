from textwrap import wrap

from drawing import HALF, LEVELS, PANEL_LINE, PHONE, SOFT, TEXT, WIDE, lines_of_text, panel, text

REPO_ICON = 'M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z'

QUIETCARE = {
    'file': 'quietcare', 'name': 'QuietCare AI', 'tools': ['React', 'Node.js', 'MongoDB', 'MediaPipe', 'FastAPI'],
    'about': 'An AI chatbot that gives deaf people emotional support. You sign to your webcam, and the app reads your signs and the emotion on your face. Then a 3D avatar replies in sign language.',
}
PROJECTS = [
    {
        'file': 'safarai', 'name': 'SafarAI', 'tools': ['Python', 'SQLite', 'Gradio'],
        'about': 'A chat assistant for bus trips in Pakistan. You ask about a route, and it finds the fare, distance and time in a database, so it does not guess.',
    },
    {
        'file': 'drama-translation', 'name': 'English to Urdu translation', 'tools': ['Python', 'PyTorch', 'Hugging Face'],
        'about': 'A model that translates English into Urdu. It learned from Pakistani drama subtitles and scores 58.92 BLEU on 500 test examples.',
    },
    {
        'file': 'py2cpp', 'name': 'Py2CPP Turbo', 'tools': ['Python', 'C++', 'Ollama', 'Gradio'],
        'about': 'You paste Python code, and an LLM rewrites it as fast C++. The app runs both versions and shows the times side by side.',
    },
    {
        'file': 'brochurai', 'name': 'BrochurAI', 'tools': ['Python', 'Ollama', 'Gradio'],
        'about': 'You give it a company website. It reads the site, picks the useful pages and writes a short brochure about the company.',
    },
]


def repo_title(name, x, y, size):
    return f'<path transform="translate({x} {y - 14})" fill="{SOFT}" d="{REPO_ICON}"/>{text(name, x + 25, y, size, TEXT, 600)}'


def tool_tags(tools, x, y):
    tags = []
    for tool in tools:
        width = len(tool) * 7.25 + 18
        tags.append(f'<rect x="{x:.1f}" y="{y}" width="{width:.1f}" height="26" rx="13" fill="{LEVELS[0]}" stroke="{PANEL_LINE}"/>')
        tags.append(text(tool, x + width / 2, y + 17, 12, SOFT, anchor='middle', font='mono'))
        x += width + 8
    return ''.join(tags)


def project_label(project):
    return f"{project['name']}. {project['about']}"


def draw_project(project, width=HALF, letters_per_line=52, line_count=3, about_size=15):
    line_height = about_size + 8
    lines = wrap(project['about'], letters_per_line)
    tags_y = 62 + line_count * line_height
    body = repo_title(project['name'], 24, 42, about_size + 3) + lines_of_text(lines, 24, 74, about_size, line_height) + tool_tags(project['tools'], 24, tags_y + 8)
    return panel(width, tags_y + 56, body, label=project_label(project), space_below=6)


def draw_quietcare():
    return draw_project(QUIETCARE, WIDE, letters_per_line=100, line_count=2, about_size=16)


def draw_project_phone(project):
    line_count = len(wrap(project['about'], 42))
    first_tools = {**project, 'tools': project['tools'][:4]}
    return draw_project(first_tools, PHONE, letters_per_line=42, line_count=line_count, about_size=17)
