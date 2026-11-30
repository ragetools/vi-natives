---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _REMOVE_INVENTORY_AMMO_BY_GUID

```c
// 0xD7510256C5C1AE15
int _REMOVE_INVENTORY_AMMO_BY_GUID(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8BF40",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_REMOVE_INVENTORY_AMMO_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up inventory id in DAT_14a922bd8, resolves the guid item, calls remove helper 141794cb0(inv+400,&out,item,0,0x7F13EB4A) and returns out; else falls back to owner ped; one shared.cs wrapper; ammo noun guessed."
}
```
