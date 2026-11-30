---
ns: WEAPON
aliases: ["REMOVE_ALL_PED_WEAPONS"]
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_ALL_PED_WEAPONS_OF_CATEGORY

```c
// 0xB6BD7F776A5B4AEC
void _REMOVE_ALL_PED_WEAPONS_OF_CATEGORY(Ped p0, int category, Hash removeReason);
```

## Parameters
* **p0**:
* **category**:
* **removeReason**:

## Research
```json
{
 "rva": "0x04A8BE80",
 "calls": 21,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Resolves ped inventory, iterates items whose info+0x30 == int arg and removes each via the _REMOVE_PED_WEAPONS_OF_TYPE helper with reason 0x8F86DE4F; scripts pass (ped, 3, 0x8F86DE4F) after HAS_PED_GOT_WEAPON fails; 4th cell unread.",
 "estimate": "WEAPON::REMOVE_ALL_PED_WEAPONS",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among MAKE_PED_DROP_WEAPON_BY_GUID < MAKE_PED_DROP_WEAPON < MAKE_PED_RELOAD < MODIFY_VEHICLE_TOP_SPEED < REMOVE_ALL_PED_WEAPONS < MODIFY_VOLUME_LOCK_LOCATION < REMOVE_PED_WEAPONS_OF_TYPE < REQUEST_WEAPON_HIGH_DETAIL_MODEL < SET_OVERRIDE_VEHICLE_MAX_SPEED; "
}
```
