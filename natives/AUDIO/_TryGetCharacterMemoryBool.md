---
ns: AUDIO
confidence: rage.tools estimate low
---
## _TRY_GET_CHARACTER_MEMORY_BOOL

```c
// 0xBA3C26DCA234FADA
BOOL _TRY_GET_CHARACTER_MEMORY_BOOL(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BFA370",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_TRY_GET_CHARACTER_MEMORY_BOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: thunk 142f73650(a,b,&out): two-level hash map DAT_147efe980/988 (outer key arg0, inner key arg1, value type 0) -> *out=int, returns found; arg0 is a perschar hash (0xE14D40F7 of the player perschar), callers test out==1 or !=0; type-1 sibling 0x9BD6 at 0x4bfa430, remover 0xBF1F; sorts between TRIGGER_MUSIC_EVENT_WITH_HASH and UNFREEZE_RADIO_STATION; the noun is a guess"
}
```
