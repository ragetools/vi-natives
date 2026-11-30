---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _GET_MODIFIER_KEYS_OF_WEAPON

```c
// 0x63D7BB8E3FF9C42E
BOOL _GET_MODIFIER_KEYS_OF_WEAPON(int p0, Any p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A84920",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "INVENTORY::_GET_MODIFIER_KEYS_OF_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "(inventory id from _INVENTORY_GET_INVENTORY_ID_FROM_PED, &guid of current ped weapon, &int[]) -> weapon table DAT_14a922bd8, guid instance lookup, 142ee4170 lists hashes into the array; true when found; noun guessed"
}
```
