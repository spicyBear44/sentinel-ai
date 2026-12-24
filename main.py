from incidents import incidents
from collections import defaultdict
from collections import Counter
from itertools import chain

def get_open_incidents(incidents):
    ids = [incident["id"] for incident in incidents if incident["status"] == "open"]
    return ids

def get_urgent_incidents(incidents):
    urg_data = [incident for incident in incidents if incident["severity"] == "high" and incident["status"] == "open"]
    return urg_data

def group_incidents_by_location(incidents):
    grouped = defaultdict(list)
    for incident in incidents:
        grouped[incident["location"]].append(incident["id"])
    return dict(grouped)

def generate_summary(incidents):
    # total = {"total" :len(incidents)}
    # all_status = dict(Counter(incident["status"] for incident in incidents))
    # high_sev = dict(Counter("high_severity" for i in incidents if i.get("severity") == "high"))
    # urg = dict(Counter("urgent" for i in incidents if i.get("severity") == "high" and i.get("status") == "open"))

    summary = {
        "total": len(incidents),
        "open": 0,
        "resolved": 0,
        "high_severity": 0,
        "urgent": 0
    }
    for i in incidents:
        if i["status"] == "open":
            summary["open"] += 1
        if i["status"] == "resolved":
            summary["resolved"] += 1
        if i["severity"] == "high":
            summary["high_severity"] += 1
        if i["severity"] == "high" and i["status"] == "open":
            summary["urgent"] += 1

    return summary


def create_incident(incident_list, location="unknown", severity="unknown", description="unknown"):
    new_id = max((item.get("id", 0) for item in incident_list), default=0) +1
    new_incident = {
        "id":new_id,
        "location": location,
        "severity":severity,
        "description":description,
        "status":"open"
    }
    incident_list.append(new_incident)
    return new_incident





