---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_RESERVED_VEHICLE_MODEL_LIMIT

```c
// 0xADDC96400AE6FA7A
BOOL _SET_RESERVED_VEHICLE_MODEL_LIMIT(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A91080",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_SET_RESERVED_VEHICLE_MODEL_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (model hash, int) -> bool: 144aa0430: model lookup 1400f6fe0 must have flag +0x14 bit0, then 143102990 returns an int slot of the per-model table 14a4a1478 (0x14-byte entries, +4) and stores the int, returns 1; gamemodes passes 0x7FFFFFFF while it uses a model (GET_ENTITY_MODEL of a spawned vehicle) and 0 when done; what the slot limits is not read; between 0x92D2 and 0xFC85 after "
}
```
