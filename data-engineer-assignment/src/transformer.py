import datetime

def transform(data):
    try:
        # skip malformed
        if not isinstance(data, dict):
            return None

        result = {
            "id": data.get("id"),
            "mail": data.get("mail"),
            "name": f"{data.get('name', '')} {data.get('surname', '')}".strip(),
            "trip": {}
        }

        # CASE 1: route
        if "route" in data:
            route = data["route"]

            result["trip"] = {
                "departure": route[0]["from"],
                "destination": route[-1]["to"],
                "start_date": route[0]["started_at"],
                "end_date": route[-1]["started_at"]  # simple version
            }

        # CASE 2: locations
        elif "locations" in data:
            locs = data["locations"]

            result["trip"] = {
                "departure": locs[0]["location"],
                "destination": locs[-1]["location"],
                "start_date": str(locs[0]["timestamp"]),
                "end_date": str(locs[-1]["timestamp"])
            }

        else:
            return None

        return result

    except Exception as e:
        print("Transform error:", e)
        return None