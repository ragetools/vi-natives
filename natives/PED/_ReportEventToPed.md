---
ns: PED
confidence: rage.tools estimate low
---
## _REPORT_EVENT_TO_PED

```c
// 0x8C75F7D783AEE16E
void _REPORT_EVENT_TO_PED(Entity p0, Entity p1, Entity p2, int p3, unsigned int p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03C11790",
 "calls": 238,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "PED::_REPORT_EVENT_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: allocates an AI event (vtable 0x14621D5C0) from (ped, ped, target, type, int, int) and queues it on the first ped; bracket REMOVE_VEG_MODIFIER_SPHERE..RESET_ENTITY_ALPHA allows REPORT_ / REQUEST_ / RESERVE_; not settled"
}
```
