---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_BLOCKED_BY_GUID

```c
// 0xC5C952003FAF24C7
void _SET_BLOCKED_BY_GUID(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E5C0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_BLOCKED_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, bool) -> 145258940 keys the guid; if the content map DAT_14a922c08 holds it, bool 1 adds the key to set DAT_14a922ce8, 0 removes it (142b2f7e0); gamemodes / vehicleracing; bracket SET_BIKE_ON_STAND..SET_BOAT_ANCHOR; meaning of the set unknown"
}
```
