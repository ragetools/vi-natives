---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REMOVE_OVERRIDE_AUDIO_GAME_OBJECT

```c
// 0xA6F645B457C34993
void _REMOVE_OVERRIDE_AUDIO_GAME_OBJECT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF7F90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_REMOVE_OVERRIDE_AUDIO_GAME_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash) -> 144851bd0: second hash resolved as audio game object type 0x96 (144e7e0f0), the map of 3F23; one call (0x446DE55C, 0xB1F2A4E8) before a door-handler cleanup"
}
```
