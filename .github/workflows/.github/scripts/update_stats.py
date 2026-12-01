
import json
import os
import urllib.request

username = "CarlosEduardo0702"
token = os.environ.get("GH_TOKEN")

headers = {
    "Accept": "application/vnd.github+json"
}

if token:
    headers["Authorization"] = f"Bearer {token}"


def get_data(url):
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request) as response:
        return json.loads(response.read())


profile = get_data(f"https://api.github.com/users/{username}")

repos = []
page = 1

while True:
    data = get_data(
        f"https://api.github.com/users/{username}/repos?per_page=100&page={page}"
    )
    if not data:
        break
    repos.extend(data)
    page += 1

stars = sum(repo["stargazers_count"] for repo in repos)
forks = sum(repo["forks_count"] for repo in repos)

languages = {}

for repo in repos:
    lang = repo.get("language")
    if lang:
        languages[lang] = languages.get(lang, 0) + 1

top_language = max(languages, key=languages.get) if languages else "Nenhuma"

stats = "\n".join([
    f"- **Repositórios públicos:** {profile['public_repos']}",
    f"- **Seguidores:** {profile['followers']}",
    f"- **Estrelas recebidas:** {stars}",
    f"- **Forks:** {forks}",
    f"- **Linguagem mais frequente:** {top_language}"
])

readme_path = "README.md"

with open(readme_path, "r", encoding="utf-8") as file:
    content = file.read()

start_marker = "<!-- STATS_START -->"
end_marker = "<!-- STATS_END -->"

start = content.index(start_marker) + len(start_marker)
end = content.index(end_marker)

content = content[:start] + "\n" + stats + "\n" + content[end:]

with open(readme_path, "w", encoding="utf-8") as file:
    file.write(content)

print("Estatisticas atualizadas!")
