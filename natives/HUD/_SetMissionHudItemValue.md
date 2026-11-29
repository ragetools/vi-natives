---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_VALUE

```c
// 0x85F3D981AA4FEC6E
void _SET_MISSION_HUD_ITEM_VALUE(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD870",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int64) -> 1444cf3c0 -> 142396780 mission HUD model qword +0x138 (binding +0xc0); 0x4A35 is then set to (value != 0); what the 64-bit value is stays open"
}
```
