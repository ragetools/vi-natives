---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_PED_WEAPONS_OF_TYPE

```c
// 0xEA2BB98924C11E6C
void _REMOVE_PED_WEAPONS_OF_TYPE(Entity p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8C060",
 "calls": 79,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,int type,hash): 142ee6ad0 walks the ped inventory (1404dd470) and removes (142ec0d10, reason 0x8F86DE4F) every item whose weapon info +0x30 == type, skipping items flagged +0x18 bit0; scripts pass 3/2/1 and 0x8F86DE4F; REMOVE_ALL_PED_WEAPONS at 0x4A8BE80 is the same walk without the skip"
}
```
