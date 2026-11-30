---
ns: ENTITY
aliases: ["_GET_ENTITY_MOST_RECENT_INTERACTION"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_ENTITY_MOST_RECENT_OWNER_DATA

```c
// 0x2C729AAE36200A80
BOOL _GET_ENTITY_MOST_RECENT_OWNER_DATA(Entity p0, Any* outData);
```

## Parameters
* **p0**:
* **outData**:

## Return value

## Research
```json
{
 "rva": "0x03C0A530",
 "calls": 20,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "142084bb0: last 0x30-byte entry of the ownership component that _SET_ENTITY_OWNER and IS_VEHICLE_STOLEN use; writes the owner entity, flags and minutes since its timestamp; scripts test out.f_30 < 10 and delete objects with no record.",
 "estimate": "ENTITY::_GET_ENTITY_MOST_RECENT_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, struct) -> 142084bb0: last 0x30-byte entry of component 144fc0920's list: other entity (+0x10), +0x18, +0x20, +0x24, +0x25, minutes since its timestamp. Scripts test out.entity == PLAYER_PED_ID and minutes >= 10. What the list records is unproven"
}
```
