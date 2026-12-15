6.1 Communication: page update to match the deck review (15 Dec 2026, items 3, 4, 5, 6, 8, 34 approved, plus image crop).
Changed: removed "Video calls: features" section; removed VoIP "calls are free" blue card; streaming speeds sentence now
"full HD (1080p) video needs about 5 Mbps, and 4K needs about 15 Mbps" (no Netflix); "Website statistics show how many people visit";
emergency calls "In most countries, works on any network, even with no credit"; descriptive alt text for all 53 photos (106 tags);
empty bands above and below 30 of the 53 u61-s*.jpg photos cropped out.

To restore:
  cp revert-u61-page-deck-sync/backup/content/lessons/body/applications-communication.html content/lessons/body/
  cp revert-u61-page-deck-sync/backup/content/lessons/images/* content/lessons/images/
  python3 generate.py
