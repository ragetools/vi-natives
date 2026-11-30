---
ns: PED
aliases: ["_SET_PED_RESPONSE_TYPE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_ROLE

```c
// 0x575318448FBD32EA
void _SET_PED_ROLE(Ped p0, int role, int value);
```

## Parameters
* **p0**:
* **role**:
* **value**:

## Research
```json
{
 "rva": "0x04BDA630",
 "calls": 1052,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Creates component 0x2003b, type<14: stores value at +0x140, transitions state +0x158 to type (FUN_14121be30), resets responses and clears held entity handles; reaches robbery-site/script-area code. Scripts pass 2 (criminals), 3 (guards), 11 (handler). | blind second reading: _SET_PED_ROLE"
}
```
