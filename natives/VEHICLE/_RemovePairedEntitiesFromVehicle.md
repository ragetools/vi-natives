---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _REMOVE_PAIRED_ENTITIES_FROM_VEHICLE

```c
// 0x2A7A3A72438480BB
BOOL _REMOVE_PAIRED_ENTITIES_FROM_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C113B0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_REMOVE_PAIRED_ENTITIES_FROM_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> BOOL: generic entity, only type byte +0x30 == 2; 1440b29c0 walks the vehicle component 141967a40 entries (0x30 bytes, flag +0x25 bit 2, entity pair +0/+4) and releases each through 1418175e0; returns 1 for a vehicle; scripts call it on a tagged vehicle just before seating a perschar ped in it; meaning guessed"
}
```
