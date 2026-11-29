---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_MOD_ITEMS_IN_SLOT_ON_VEHICLE

```c
// 0xE51D7285C47A12D1
void _GET_MOD_ITEMS_IN_SLOT_ON_VEHICLE(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A84490",
 "calls": 10,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_MOD_ITEMS_IN_SLOT_ON_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> 143817190(ecs id, slot): component 0x1E +0x2e0 item key looked up in vehicle item table DAT_14a922f20, entries whose slot list holds the slot hash returned as a script array; scripts pass slot hashes (0xFF4FB4A6, 0xBC96A7E5) and remove each result with 0xBAF45734DD937C4E"
}
```
