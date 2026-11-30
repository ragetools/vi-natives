---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PED_RIDING_ON_VEHICLE

```c
// 0x715BFA1C508041A0
BOOL _IS_PED_RIDING_ON_VEHICLE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0800",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_145e53540: ped component FUN_144eda820 (the one IS_PED_CUFFED reads) byte +0x12 bit 6; scripts use it as an alternative to IS_PED_ON_VEHICLE, then compare 0xBE6D's vehicle with a tow truck | third blind reading agrees: _IS_PED_RIDING_ON_VEHICLE"
}
```
