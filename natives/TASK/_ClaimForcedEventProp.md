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
 "estimate_evidence": "142dfb680 looks the hash up in map 14ab76a58, adds component 0x39 to the entity storing {record, ped, int, entity} (or a 0xa0 command for clones); introprologue calls it on a carried duffle bag with the player ped after TASK_CARRIABLE"
}
```
