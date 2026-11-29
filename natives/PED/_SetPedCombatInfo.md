---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_COMBAT_INFO

```c
// 0x65906998C42CE8FF
void _SET_PED_COMBAT_INFO(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7C40",
 "calls": 244,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "CPed -> looks the hash up in definition table DAT_149e407a8/b0 (0x38-byte entries) and stores it at ped component +0x17FC; scripts pass joaat(\"aggressive\") 0xC91D8B07 (121x), \"LAW\", \"DEFAULT\"; bracket prefix SET_PED_COMBAT_ between ATTRIBUTES and MOVEMENT; no list name fits"
}
```
