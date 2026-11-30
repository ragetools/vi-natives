---
ns: WEAPON
aliases: ["_CAN_PED_EQUIP_ITEM"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CAN_PED_DROP_WEAPON_GUID

```c
// 0xC19A80D20BE2AE9D
BOOL _CAN_PED_DROP_WEAPON_GUID(Ped p0, Any* weapon_guid);
```

## Parameters
* **p0**:
* **weapon_guid**:

## Return value

## Research
```json
{
 "rva": "0x04A7F600",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Ped plus weapon guid check, called when weapon not throwable and ped not in a scenario; precedes building an action struct with a guid. Verb a guess. | third blind reading agrees: _CAN_PED_DRAW_WEAPON_GUID"
}
```
