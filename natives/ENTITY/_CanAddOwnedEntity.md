---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CAN_ADD_OWNED_ENTITY

```c
// 0xE53F76C4D9FAB147
BOOL _CAN_ADD_OWNED_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C05F40",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_CAN_ADD_OWNED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> bool: entity id (1429e11e0) looked up in the sorted 12-byte table DAT_147bc4f40 (count word 147bc4f48, cap 0x80) by 1429e78c0: true when the table has room or already holds it; callers then call 0xF9190E61D22BD052 (wave-3 _ADD_OWNED_ENTITY) on success; noun from that low neighbour; sorts before _CAN_PED_CARRY_ANOTHER_ENTITY"
}
```
