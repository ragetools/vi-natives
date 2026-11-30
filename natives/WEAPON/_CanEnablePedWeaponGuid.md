---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus
---
## _CAN_ENABLE_PED_WEAPON_GUID

```c
// 0x78E8893BD9BFBF72
BOOL _CAN_ENABLE_PED_WEAPON_GUID(Ped p0, Any* weaponGuid, BOOL* canEnable);
```

## Parameters
* **p0**:
* **weaponGuid**:
* **canEnable**:

## Return value

## Research
```json
{
 "rva": "0x04A7F530",
 "calls": 21,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, guid*, bool*) -> found: finds the weapon guid in the ped inventory (14255abd0) and writes NOT(item +0x60 bit 0); scripts call 0xD323 (which toggles that bit) when the out value is set, after GET_PED_WEAPON_GUID_AT_ATTACH_POINT | blind second reading: _CAN_ATTACH_PED_WEAPON_GUID"
}
```
