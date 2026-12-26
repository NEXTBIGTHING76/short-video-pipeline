# Storyboards

Store one JSON shot list per approved script. `sample-30s.json` is the complete example and follows the canonical contract in [`../schemas/storyboard.schema.json`](../schemas/storyboard.schema.json). The shot list uses contiguous time ranges, stable shot IDs, and separate camera, lighting, and audio cues. Keep spoken wording aligned with the approved script; do not use storyboard edits as an unreviewed script rewrite.

Validate from the repository root with `python tests/smoke_test.py` or validate your own file using `jsonschema` and the canonical schema.
