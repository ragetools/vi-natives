---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_HOLDING_INVENTORY_ITEM

```c
// 0xD0E93B68BF567D00
BOOL _IS_PED_HOLDING_INVENTORY_ITEM(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C18180",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_HOLDING_INVENTORY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: 144c185b0: 144da28f0(+0x9c), then ped component 144f3e9a0(id,0,-1) (the held-item component _GET_MOBILE_PHONE_STATE_FOR_PED reads, +0x1e0/+0x3f0) and 1417898e0(comp, 0); shared tests it on the player in both senses; what it checks beyond a held item is not shown"
}
```
