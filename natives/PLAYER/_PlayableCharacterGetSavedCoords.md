---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PLAYABLE_CHARACTER_GET_SAVED_COORDS

```c
// 0x09A6B5209290F4AF
Entity _PLAYABLE_CHARACTER_GET_SAVED_COORDS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD35C0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "PLAYER::_PLAYABLE_CHARACTER_GET_SAVED_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float* out) -> Vector3: singleton DAT_14a4b9c50 +0x260 position, +0x2a0 float out; script falls back to 0xD067A1AF27B1112F when it is zero"
}
```
