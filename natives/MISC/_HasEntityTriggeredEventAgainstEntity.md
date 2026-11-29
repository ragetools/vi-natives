---
ns: MISC
confidence: rage.tools estimate low
---
## _HAS_ENTITY_TRIGGERED_EVENT_AGAINST_ENTITY

```c
// 0x15FA506FF1BA23FF
BOOL _HAS_ENTITY_TRIGGERED_EVENT_AGAINST_ENTITY(Entity p0, int p1, Entity p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C1B020",
 "calls": 187,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "MISC::_HAS_ENTITY_TRIGGERED_EVENT_AGAINST_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept, no bracket; second pass found the core 0x1451ac800 runs on the entity law component (FUN_144fc04a0, the one 0x5DC1 _GET_ENTITY_FACTION reads) and tests records of type 0/1/4 against the other entity (pool 0x14abb6918) and optional coords; the record kind is still unnamed, so the noun stays a guess"
}
```
