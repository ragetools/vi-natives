---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _SET_LONGARM_CARRY_LIMIT

```c
// 0x8534B36C6846E0EF
BOOL _SET_LONGARM_CARRY_LIMIT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A90490",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_SET_LONGARM_CARRY_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, int) -> bool: DAT_14a922bd8 record, 141aac8d0(rec+400, n) sets +0x234 = clamp(n, 0, +0x24c), counts class-3 items (140d52a40) and drops the excess; 0xE099 restores +0x3cc; a script sets 1 for the player with SET_PED_USING_ACTION_MODE; must sort below 0x13F6 and _SET_MAX_HELI_WEAPON_BURST"
}
```
