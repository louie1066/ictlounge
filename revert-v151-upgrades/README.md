Revert v151 (add-new-fish-to-aquarium / drip-acclimate-sensitive-fish)
- drip-acclimate-sensitive-fish-step8.svg: original (airline clip beside tube, no label, arrow on tube). Copy back to images/.
- scripts/make_newfish_diagrams.py, emit(13): original clip was R(380, 118, 14, 16, ...) with no label, and the arrow was arrow(424, 156, 442, 182, "#0369a1", 4). Put those back in the b list.
- guides.csv.before: copy over guides.csv to undo the step_images / step_image_alts changes (add-new-fish step 2, drip step 1).
- scripts/rows_v151.py: sets those two slots using test-aquarium-water-step9.svg (results card).
