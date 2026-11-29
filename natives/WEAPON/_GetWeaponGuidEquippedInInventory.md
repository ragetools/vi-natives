---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_WEAPON_GUID_EQUIPPED_IN_INVENTORY

```c
// 0xC09B62A1DA9B69FB
void _GET_WEAPON_GUID_EQUIPPED_IN_INVENTORY(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A87AD0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "WEAPON::_GET_WEAPON_GUID_EQUIPPED_IN_INVENTORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory id, &guid) -> map DAT_14a922bd8 record +400, 140d52800 returns the owner's current weapon GUID (empty DAT_14abb6900) copied out; scripts compare it with stored GUIDs"
}
```
