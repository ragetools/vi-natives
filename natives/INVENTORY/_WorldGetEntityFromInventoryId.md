---
ns: INVENTORY
aliases: ["_WORLD_GET_ENTITY_FROM_ID"]
confidence: rage.tools estimate low
---
## _WORLD_GET_ENTITY_FROM_INVENTORY_ID

```c
// 0xB5AD4707FB5E74A2
Entity _WORLD_GET_ENTITY_FROM_INVENTORY_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E930E0",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "INVENTORY::_WORLD_GET_ENTITY_FROM_INVENTORY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "1420A02D0 looks the inventory id up in registry 0x14A922BD8 (140B44D50) and returns the handle of its +0x130 owner entity; scripts check IS_ENTITY_A_PED on it and pass it as owner to _SET_ENTITY_OWNER."
}
```
