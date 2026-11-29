---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_HAS_VALUE

```c
// 0x4A35BECC7F043BEC
void _SET_MISSION_HUD_ITEM_HAS_VALUE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD8C0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_HAS_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> 1444cf3a0 -> 142396740 mission HUD model byte +0x190 (binding +0xb8); every site passes (value given to 0x85F3 != 0)"
}
```
