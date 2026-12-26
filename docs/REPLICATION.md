# Reproduce or challenge the result

## What is reproducible now
The package reproduces all summary arithmetic with no media. The capture scripts reproduce the original contact-sheet method if the matching contributor-supplied MP4s are available. They are adapted from the actual analysis scripts (relative output path instead of temporary path). Human annotators, not scripts, selected boundaries and classified mechanics. The raw video is not distributed; therefore a third party cannot independently inspect every source from this repository alone. Obtain footage from its rightful providers or supply fresh equivalent recordings.

## Requirements and command order
Python 3.10+, FFmpeg/ffprobe in PATH, Pillow for contact sheets. From this repository root:

```sh
python scripts/summarize.py
python -m pip install -r requirements.txt
# With permission, put the original matching files in upload/; use manifest to check hashes.
python scripts/inventory.py
python scripts/details.py
python scripts/endpoints.py
python scripts/activation.py
```

- `inventory.py`: decode each video, select every 120th recorded frame (~2 s), scale to 640×360 and make four-column contact sheets.
- `routes.py`: the original manually selected route search windows, padded around transitions; side L/R tells which HUD crop to use. These are not the finalized endpoint values.
- `details.py`: seek to each window, select every 15th decoded frame (~0.25 s), crop hit/damage counters and Heat gauge, write timestamped sheets and mid-route stills.
- `endpoints.py`: montage of first/last samples, one-second gauge strips and portraits to cross-check endpoints and identities.
- `activation.py`: narrow eight Heat Burst windows; every sixth decoded frame (~0.10 s), five-column sheets.
- `summarize.py`: from recorded annotations, verifies duration arithmetic and regenerates descriptive statistics.

Video captions use nominal frame spacing after a seek. At 60 fps these grids are 120, 15 and 6 video frames respectively. Actual presentation timestamps, repeated frames, seeking, editing or capture stalls can introduce discrepancies. For disputes, use original presentation timestamps and adjacent full-resolution frames; do not infer exact engine frames or hitstop solely from video. Review the frame before and after each event.

## Independent audit checklist
1. Validate source bytes or clearly identify a different recording; log patch and provenance.
2. Sample at original resolution. Independently segment the clip before consulting labels.
3. Check attacker/defender, side, initial Heat, starter and final hit count.
4. Record nearest frames bracketing each transition; distinguish Heat camera from actual freeze.
5. Check for edits, repeated frames and continuity at clip joins. Flag left/right censoring.
6. Assign evidence class; do not interpret meter change as a specific move without confirmation.
7. Submit alternate annotations with route/sample ID, timestamp, frame evidence or an authorized source link, and justification.
8. Preserve initial and revised values in a changelog; do not replace disagreeing observations invisibly.

## Known continuity checks
B04 (11916→11917): matching position/action and HUD, 19 hits / 122 damage at seam. B17 (11919→11920): final 36 hits / 159 damage and pose continue. B23 (11920→11921): final 23 hits / 200 damage and pose continue. B29 is a 4-hit / 42-damage insert not timed as a full route. This is visual continuity, not proof of original unedited recording integrity.

## Non-Heat route challenge
B07, 11918, 32.00–52.25 nominal seconds, Jin versus Kuma: inspect gauge throughout, especially before launch; verify no prior Heat resource or Heat-enabled property is needed. If it fails that test, reclassify it. If reproduced from a fresh no-Heat state, the route is evidence of a possible very long combo without Heat, not evidence of the typical average.

## Evidence sharing
Use your own match footage, permissioned footage, authorized links or short timestamps; do not upload entire third-party compilations without rights. The package contains no raw video or extracted gameplay screenshots. Provide a public video link and appropriate credits if available.
