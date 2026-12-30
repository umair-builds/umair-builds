import re
from pathlib import Path

from drawing import GREEN, TEXT

ICONS = Path(__file__).parent / 'icons'
NAMES = {
    'javascript': 'JavaScript', 'typescript': 'TypeScript', 'python': 'Python', 'cplusplus': 'C++', 'dotnet': 'C#', 'git': 'Git',
    'react': 'React', 'nextdotjs': 'Next.js', 'redux': 'Redux', 'tailwindcss': 'Tailwind', 'gradio': 'Gradio', 'vercel': 'Vercel',
    'rubyonrails': 'Ruby on Rails', 'nodedotjs': 'Node.js', 'express': 'Express', 'fastapi': 'FastAPI', 'flask': 'Flask', 'mongodb': 'MongoDB',
    'pytorch': 'PyTorch', 'tensorflow': 'TensorFlow', 'mediapipe': 'MediaPipe', 'huggingface': 'Hugging Face', 'ollama': 'Ollama', 'jupyter': 'Jupyter',
}
LIGHTER_COLORS = {
    'express': TEXT, 'flask': TEXT, 'ollama': TEXT, 'vercel': TEXT, 'nextdotjs': TEXT,
    'cplusplus': '#659ad2', 'dotnet': '#9a86f5', 'redux': '#a07fdc', 'python': '#5a9fd4', 'typescript': '#4a93dd', 'rubyonrails': '#f0504a',
    'linkedin': '#4a9be8', 'mail': GREEN,
}


def icon(slug, x, y, size):
    source = (ICONS / f'{slug}.svg').read_text()
    outline = re.search(r'<path d="([^"]+)"', source).group(1)
    drawn_size = int(re.search(r'viewBox="0 0 (\d+)', source).group(1))
    color = LIGHTER_COLORS.get(slug) or re.search(r'fill="([^"]+)"', source).group(1)
    return f'<path transform="translate({x:.1f} {y:.1f}) scale({size / drawn_size:.3f})" fill="{color}" d="{outline}"/>'
