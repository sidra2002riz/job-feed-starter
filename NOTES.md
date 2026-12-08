What broke: min_years() took the highest number in a range ("0-2 yrs" read as 2), so freshers were dropped.
City aliases and dedupe were case-sensitive, so "bangalore"/"PUNE" and duplicate posts slipped through.
Changed: min_years uses the first number; normalize_city lowercases before alias lookup;
dedupe keys on lowercased company + title + normalized city.
Added: search() in feed.py (city, title substring, fresher_only, newest first) and Flask GET /jobs.
Made load() path-independent.
Threw away: a frontend page (chose backend track only); considered FastAPI, kept Flask for fewer dependencies.
Not done: no extra tests for search(); some "Senior" titles are marked Fresher in the data and I kept them as-is.
Limits: free host sleeps when idle, so the first request is slow.
