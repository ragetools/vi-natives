---
ns: VEHICLE
aliases: ["_GET_POSSIBLE_PRESETS_FOR_VEHICLE"]
confidence: rage.tools estimate low
---
## _GET_POSSIBLE_LINKED_ITEMS_FOR_VEHICLE

```c
// 0xC16C62D9131B10A7
void _GET_POSSIBLE_LINKED_ITEMS_FOR_VEHICLE(Vehicle p0, Any* p1);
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
 "estimate": "VEHICLE::_GET_POSSIBLE_LINKED_ITEMS_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "CVehicle inventory component (144e68150) +0x2e0 vehicle item, 143816a40 lists that item's linked items (same table/list as 0x5E7295BC62A9C0D7) into the script array; scripts foreach it; noun guessed"
}
```
