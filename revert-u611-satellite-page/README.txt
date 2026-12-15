6.11 Satellite systems: page update (15 Dec 2026, items 1-17, D1-D5, B1-B3 approved).
Added: atomic clock accuracy, GLONASS/Galileo/BeiDou, sat nav characteristics and table rows ("No paper maps needed" replaced),
GIS definition, GIS queries, GIS uses (crime and public health, farming and wildfire), GIS table rows ("Large amounts of data needed" reworded),
"Inside a communication satellite" section, radio waves and frequency change, why satellites not cables, media table rows
(scrambled paid TV; weather row now includes trees and dish direction), descriptive alt text for 23 pictures, 4 key words, 3 blue cards.
Diagrams: u611-gps-position.svg and u611-gis-layers.svg redrawn; u611-uplink-downlink.svg labels added;
new u611-satellite-parts.svg and u611-satnav-route.svg. Diagram script: claude/unit6-diagrams-u611.py in the project.

To restore:
  cp revert-u611-satellite-page/backup/content/lessons/body/satellite-systems.html content/lessons/body/
  cp revert-u611-satellite-page/backup/content/lessons/lessons.json content/lessons/
  cp revert-u611-satellite-page/backup/content/lessons/images/* content/lessons/images/
  rm content/lessons/images/u611-satellite-parts.svg content/lessons/images/u611-satnav-route.svg
  python3 generate.py
