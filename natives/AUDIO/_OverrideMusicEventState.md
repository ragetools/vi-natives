---
ns: AUDIO
confidence: rage.tools estimate low
---
## _OVERRIDE_MUSIC_EVENT_STATE

```c
// 0x002A59EEA87021CF
void _OVERRIDE_MUSIC_EVENT_STATE(Hash p0);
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
 "estimate_evidence": "144c05d90: music manager 14ab73228 +0x130 (as PREPARE_MUSIC_EVENT): binary search of the hash in the current music object's child list, then applies it (1458a4db0); scripts pass 0x72370C52 at cleanup"
}
```
