---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_BLOOD_POOLS_ENABLED_FOR_PED

```c
// 0x6D1F986F8011C5A2
void _SET_BLOOD_POOLS_ENABLED_FOR_PED(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BD5D10",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,bool) -> 144be3990: 1439e4470/4450 clear/set mask 0xA in +0x1408 of the ped damage-set object (140938fd0), siblings 0x2BDC/0xCB20; called right after _ADD_BLOOD_POOLS_FOR_PED before killing the ped | third blind reading agrees: _SET_BLOOD_POOLS_ENABLED"
}
```
