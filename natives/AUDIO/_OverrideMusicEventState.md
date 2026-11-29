---
ns: AUDIO
confidence: rage.tools estimate low
---
## _OVERRIDE_MUSIC_EVENT_STATE

```c
// 0x002A59EEA87021CF
void _OVERRIDE_MUSIC_EVENT_STATE(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF6E90",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_OVERRIDE_MUSIC_EVENT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 144520740(DAT_14ab73228) = music manager +0x130 (PREPARE_MUSIC_EVENT uses the same +0x130): binary search of the hash in a game object's child list then 1458a4db0; body identical to 732F; hashes 0x6860FEC6/0x9EC3A41C/0x318E859F/0x72370C52 unresolved; verb chosen only to fit LOCK_R..PAUSE_S"
}
```
