---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ADD_VEHICLE_DATA_PRESET

```c
// 0xF8D9720AB9633C40
void _ADD_VEHICLE_DATA_PRESET(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E390",
 "calls": 83,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_ADD_VEHICLE_DATA_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle CVehicle, hash) -> FUN_144abe000: vehicle component 0x1E (FUN_144e68150); FUN_143d1e490 finds the hash in the sorted table DAT_14ab83eb8 / DAT_14ab83ec0 (key at +0x20, enabled flag +0x19) and applies the entry (FUN_143d1e560); 0x6641 applies from the same table; 83 calls, 0xBCD8A25F most often; sorts before ADD_BOUNDS_TO_AGGREGATE_VOLUME (0x4a7e500)"
}
```
