---
ns: OBJECT
confidence: rage.tools estimate low
---
## _RESET_GUID_ENTITY_TIMER

```c
// 0x48F4E68CB83A49BF
void _RESET_GUID_ENTITY_TIMER(Entity p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C16890",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "OBJECT::_RESET_GUID_ENTITY_TIMER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (16-byte Guid, bool, int ms 5000 / 10000) -> 140b60a80(buf, guid) then 14323eae0(manager 141cd6820(), buf, bool, ms); callers pass a Guid compared with Guid.Empty; between REMOVE_PICKUP and SET_ACTIVATE_OBJECT_PHYSICS_AS_SOON_AS_IT_IS_UNFROZEN; the operation is not identified"
}
```
