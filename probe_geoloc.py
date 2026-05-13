#\!/usr/bin/env python3
"""Quick probe: does Algolia include _geoloc or any lat/lng on used-item hits?"""
import os
import requests, json

ALGOLIA_APP_ID  = os.environ.get("ALGOLIA_APP_ID", "")
ALGOLIA_API_KEY = os.environ.get("ALGOLIA_API_KEY", "")
ALGOLIA_INDEX   = os.environ.get("ALGOLIA_INDEX", "cD-guitarcenter")

r = requests.post(
    f"https://{ALGOLIA_APP_ID.lower()}-dsn.algolia.net/1/indexes/*/queries",
    headers={
        "x-algolia-application-id": ALGOLIA_APP_ID,
        "x-algolia-api-key": ALGOLIA_API_KEY,
        "Content-Type": "application/json",
    },
    json={"requests": [{
        "indexName": ALGOLIA_INDEX,
        "facetFilters": ["categoryPageIds:Used", "condition.lvl0:Used"],
        "hitsPerPage": 5, "page": 0, "query": "",
        "attributesToRetrieve": ["*"]
    }]},
    timeout=20
)
hits = r.json()["results"][0]["hits"]
for hit in hits:
    geo_fields = {k: v for k, v in hit.items()
                  if any(x in k.lower() for x in ["geo", "lat", "lng", "lon", "coord", "store"])}
    print(json.dumps(geo_fields, indent=2))
    print("---")
