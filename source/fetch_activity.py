import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

LOGIN = 'umair-builds'
ACTIVITY_FILE = Path(__file__).parent / 'activity.json'
LEVELS = {'NONE': 0, 'FIRST_QUARTILE': 1, 'SECOND_QUARTILE': 2, 'THIRD_QUARTILE': 3, 'FOURTH_QUARTILE': 4}
QUERY = '''
query($login: String!) {
  user(login: $login) {
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC) { totalCount }
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
  }
}
'''


def ask_github():
    body = json.dumps({'query': QUERY, 'variables': {'login': LOGIN}}).encode()
    headers = {'Authorization': f"Bearer {os.environ['GITHUB_TOKEN']}", 'Content-Type': 'application/json'}
    with urlopen(Request(os.environ['GITHUB_GRAPHQL_URL'], body, headers), timeout=30) as response:
        reply = json.load(response)
    if reply.get('errors'):
        raise SystemExit(f"GitHub returned an error: {reply['errors']}")
    return reply['data']['user']


def read_days(user):
    weeks = user['contributionsCollection']['contributionCalendar']['weeks']
    return [
        {'date': day['date'], 'count': day['contributionCount'], 'level': LEVELS[day['contributionLevel']]}
        for week in weeks for day in week['contributionDays']
    ]


def main():
    user = ask_github()
    activity = {'repos': user['repositories']['totalCount'], 'days': read_days(user)}
    ACTIVITY_FILE.write_text(json.dumps(activity) + '\n')
    print(f"{activity['repos']} repos, {len(activity['days'])} days")


main()
