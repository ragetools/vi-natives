---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus
---
## _GET_PED_EQUIPPED_WEAPON_GUID

```c
// 0x4507AB24F1A1BD0E
void _GET_PED_EQUIPPED_WEAPON_GUID(Ped p0, Any* outGuid);
```

## Parameters
* **p0**:
* **outGuid**:

## Research
```json
{
 "rva": "0x04A85010",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "ped weapon manager (144f3a1d0 +0x1410) slot 0 (+0xB8) guid copied to the script struct when both halves are set; script compares it with default after _IS_PED_HOLDING_WEAPON_AT_ATTACH_POINT | blind second reading: _GET_PED_ATTACHED_WEAPON_GUID"
}
```
