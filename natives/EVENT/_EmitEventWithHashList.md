---
ns: EVENT
aliases: ["_EMIT_EVENT_TO_ENTITY_LIST"]
confidence: rage.tools estimate low
---
## _EMIT_EVENT_WITH_HASH_LIST

```c
// 0xB9045DB19E7155F4
void _EMIT_EVENT_WITH_HASH_LIST(int p0, Any p1, int p2, BOOL p3, Entity p4);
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
 "estimate": "EVENT::_EMIT_EVENT_WITH_HASH_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "calls the script event sender 141ab0880 with fixed type 0x31FFE8BB, the array data +0x28 and count +8, then dispatches via 140bb9650; one call passes an award hash array"
}
```
