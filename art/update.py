"""Redraw the mandala and the ink from the last year of GitHub activity."""
import json, os, re, urllib.request
from pathlib import Path
from ink import sheet
from mandala import mandala

ROOT = Path(__file__).resolve().parent.parent
QUERY = """{user(login:"Bhushan-Aditya"){contributionsCollection{contributionCalendar{
totalContributions weeks{contributionDays{date contributionCount}}}}}}"""

request = urllib.request.Request(
    "https://api.github.com/graphql", json.dumps({"query": QUERY}).encode(),
    {"Authorization": "bearer " + os.environ["GH_TOKEN"], "Content-Type": "application/json"})
with urllib.request.urlopen(request, timeout=30) as response:
    data = json.load(response)
calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
days = [d for w in calendar["weeks"] for d in w["contributionDays"]]
total, active = calendar["totalContributions"], sum(d["contributionCount"] > 0 for d in days)
if not total:
    raise SystemExit("No activity came back, so the pictures were left alone.")

(ROOT / "images/mandala.svg").write_text(mandala(days))
(ROOT / "images/ink.svg").write_text(sheet(calendar["weeks"])[0])
readme = ROOT / "README.md"
text, found = re.subn(r"\d+ contributions over \d+ days", f"{total} contributions over {active} days", readme.read_text())
if found != 1:
    raise SystemExit("Could not find the caption to update.")
readme.write_text(text)
print(total, "contributions over", active, "days")
