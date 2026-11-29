---
ns: TASK
confidence: rage.tools estimate low
---
## _CLAIM_FORCED_EVENT_PROP

```c
// 0xC1C7C0904B53C419
void _CLAIM_FORCED_EVENT_PROP(Entity p0, int p1, Entity p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x0445C6E0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "TASK::_CLAIM_FORCED_EVENT_PROP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, ped, int): 142dfb680 finds the hash in the map DAT_14ab76a58, adds component 0x39 to the entity (140651480) and stores {record, ped handle, int, entity}; one call: (carriable from 0x6F91CCCA, 0x492B95B8, PLAYER_PED_ID, 0) after TASK_CARRIABLE; sorts after 0xE57D (estimate _CLAIM_FORCED_EVENT_PERSCHAR) and before CLEAR_FOCUS"
}
```
