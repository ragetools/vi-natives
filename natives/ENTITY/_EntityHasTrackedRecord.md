---
ns: ENTITY
confidence: rage.tools estimate low
---
## _ENTITY_HAS_TRACKED_RECORD

```c
// 0xDFBDBA6EC647BCFA
BOOL _ENTITY_HAS_TRACKED_RECORD(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C08130",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_ENTITY_HAS_TRACKED_RECORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int) -> 142617590 -> 141bf49e0(ent, type, 1): looks the entity handle up in a global hash map (DAT_147661240/238) and checks record byte +0xc == type and a flag bit of +0xd. Always type 0, with IS_ENTITY_ON_SCREEN, visibility tracking and pinned map entities. Name a guess"
}
```
