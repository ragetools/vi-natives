---
ns: PED
aliases: ["IS_PED_INCAPACITATED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PED_INCAPACITATED

```c
// 0x2BFDD4D201674F42
BOOL _IS_PED_INCAPACITATED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD4730",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Ped +0x9c combat/health component -> FUN_145451d80, bit 4 of byte +0x41; scripts count it with IS_PED_DEAD_OR_DYING, IS_PED_FATALLY_INJURED and WAS_PED_KNOCKED_OUT as an unusable ped; RDR2 name, unused, in window, cells fit | third blind reading agrees: IS_PED_INCAPACITATED"
}
```
