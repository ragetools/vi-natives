---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CLAIM_FORCED_EVENT_PERSCHAR

```c
// 0xE57D5A7C8314EA1C
void _CLAIM_FORCED_EVENT_PERSCHAR(int p0, Entity p1, BOOL p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x0445C610",
 "calls": 26,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "UNKNOWN::_CLAIM_FORCED_EVENT_PERSCHAR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, perschar class 0x830B8272=joaat CPersistentCharacter, bool x3): queues a 0x18-byte command (vtable 146622ff0, perschar id) into a map keyed by the hash in the 142de6xxx module shared with 67680; scripts pass jason/lucia perschars; words invented, sorts between CHANGE_PLAYER_PED and CLEAR_FOCUS"
}
```
