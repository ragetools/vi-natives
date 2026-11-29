---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _EMIT_EVENT_TO_ENTITY_LIST

```c
// 0xB9045DB19E7155F4
void _EMIT_EVENT_TO_ENTITY_LIST(int p0, Any* p1, int p2, BOOL p3, Entity p4);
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
 "rva": "0x044BDE70",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_EMIT_EVENT_TO_ENTITY_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (target, array, int, bool, 2-cell thread id); 1444f6ea0 calls the script event sender 141ab0880 with fixed type 0x31FFE8BB, array +0x28 and count +8; 0x17B3E5EBDB922FB6 is the full form of the same sender; words chosen to sort before EVALUATE_PED_CARRIABLE_STRUGGLE_AVAILABLE"
}
```
