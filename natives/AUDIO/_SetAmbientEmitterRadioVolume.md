---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_AMBIENT_EMITTER_RADIO_VOLUME

```c
// 0xC7AD452EE867FB7E
BOOL _SET_AMBIENT_EMITTER_RADIO_VOLUME(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF82B0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_SET_AMBIENT_EMITTER_RADIO_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (emitter hash, float) -> bool: value clamped to 0..1 -> 14246fe80; scripts pass 0.5 and 0.65 for emitters 0xE9F0570E/0x6F500397 (the ones 0D4C overrides)"
}
```
