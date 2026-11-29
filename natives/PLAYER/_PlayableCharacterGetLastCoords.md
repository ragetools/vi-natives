---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYABLE_CHARACTER_GET_LAST_COORDS

```c
// 0x42FA75E5B4CCD887
Entity _PLAYABLE_CHARACTER_GET_LAST_COORDS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD3560",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "PLAYER::_PLAYABLE_CHARACTER_GET_LAST_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float* out) -> Vector3: singleton DAT_14a4b9c50 +0x270 position, +0x2a4 float out; 0x09A6B5209290F4AF returns the +0x260/+0x2a0 pair; owner of the singleton unknown; earlier estimate family"
}
```
