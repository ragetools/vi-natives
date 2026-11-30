---
ns: PED
aliases: ["_GET_IS_PED_AIMING_WEAPON"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_IS_PED_ALLOWED_TO_INTERACT

```c
// 0xFD2A24DE2B008690
BOOL _GET_IS_PED_ALLOWED_TO_INTERACT(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCB1C0",
 "calls": 47,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Returns bit 0 of a flag byte at +0xe6a in a ped component; scripts gate on it for the player together with IS_PED_AIMING and gameplay cam rendering. | third blind reading agrees: _GET_IS_PED_ALLOWED_TO_INTERACT"
}
```
