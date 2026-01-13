import os
import requests
import matplotlib.pyplot as plt

GH_TOKEN = os.environ.get("GH_TOKEN")
USER = os.environ.get("USER")

if GH_TOKEN is None:
    raise ValueError("GH_TOKEN environment variable not set")

headers = {"Authorization": f"token {GH_TOKEN}"}

# Get all repos
repos = requests.get(f"https://api.github.com/users/{USER}/repos", headers=headers).json()

traffic_data = []

for r in repos:
    name = r["name"]
    views = requests.get(
        f"https://api.github.com/repos/{USER}/{name}/traffic/views",
        headers=headers
    ).json()
    count = views.get("count", 0)
    traffic_data.append((name, count))

# Sort by most viewed
traffic_data.sort(key=lambda x: x[1], reverse=True)

# Plot
names = [x[0] for x in traffic_data]
counts = [x[1] for x in traffic_data]

plt.figure(figsize=(12,6))
plt.barh(names, counts)
plt.title("GitHub Repo Traffic (Last 14 Days)")
plt.xlabel("Views")
plt.gca().invert_yaxis()
plt.show()
