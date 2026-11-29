---
ns: ENTITY
confidence: rage.tools estimate low
---
## _PREVENT_ENTITY_FROM_BEING_LOOTED

```c
// 0xFB52909D66F4178B
void _PREVENT_ENTITY_FROM_BEING_LOOTED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C0FDC0",
 "calls": 24,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_PREVENT_ENTITY_FROM_BEING_LOOTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bool): resolves class 0x9423cddb (140c51680), 14282ffd0 adds (bool) or removes the entity handle in a hash set at DAT_1478b0060/68; 22 of 24 calls pass 1 next to SET_BLOCKING_OF_NON_TEMPORARY_EVENTS / SET_VEHICLE_DOORS_LOCKED; what the set means is unread; bracket _PRELOAD_POSTFX..PROCESS_ENTITY_ATTACHMENTS"
}
```
