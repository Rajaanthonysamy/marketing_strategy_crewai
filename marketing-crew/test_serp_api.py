from serpapi import GoogleSearch

params = {
  "currentUser": "[object Object]",
  "api_key": "d17cdd2b375f80f0475511df6763dbd3a59563a0845972eb4010bdd694c10076",
  "engine": "google",
  "q": "Coffee",
  "location": "Austin, Texas, United States",
  "google_domain": "google.com",
  "gl": "us",
  "hl": "en"
}

search = GoogleSearch(params)
results = search.get_dict()
