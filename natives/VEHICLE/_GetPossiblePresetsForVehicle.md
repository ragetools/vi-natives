---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_POSSIBLE_PRESETS_FOR_VEHICLE

```c
// 0xC16C62D9131B10A7
void _GET_POSSIBLE_PRESETS_FOR_VEHICLE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A85620",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_POSSIBLE_PRESETS_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, &array) -> 144aac8c0: CVehicle, inventory component 0x1E (144e68150) +0x2e0 vehicle item, 143816a70 lists that item's linked items (same table and list as 5E72); scripts test membership then call 0x6641A3E95C5A9BCF(veh, hash) (wave3 _APPLY_VEHICLE_DATA_PRESET); X_ITEM sorts before X so it follows 5E72"
}
```
