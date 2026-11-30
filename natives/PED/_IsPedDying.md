---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _IS_PED_DYING

```c
// 0x8056C6514B649B62
BOOL _IS_PED_DYING(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD0200",
 "calls": 1379,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> per-entity health state byte table DAT_147c331d8[guid] == 3; 1379 calls beside IS_PED_DEAD_OR_DYING, WAS_PED_KNOCKED_OUT and _IS_PED_ACTIVE to drop a ped that is going down",
 "estimate": "PED::_IS_PED_DYING",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: before IS_PED_DRUNK; health state byte (see 0x7B4746AD264EF619) ==3; called beside IS_PED_DEAD_OR_DYING, WAS_PED_KNOCKED_OUT and IS_PED_FATALLY_INJURED; IS_PED_DOING_DRIVEBY < IS_PED_DY < IS_PED_EVASIVE_DIVING"
}
```
