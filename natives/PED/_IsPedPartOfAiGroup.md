---
ns: PED
aliases: ["_IS_PED_PAIRED_WITH_ENTITY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PED_PART_OF_AI_GROUP

```c
// 0xBF558117C8A3D062
BOOL _IS_PED_PART_OF_AI_GROUP(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF5DB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "True when the pool DAT_14aa552d8 scan (shared with 0x9272) finds a live group whose member list holds the ped; 0x9272 returns that group's handle; sorts after _IS_PED_OPERATING_VEHICLE | third blind reading agrees: _IS_PED_IN_ANY_AI_GROUP"
}
```
