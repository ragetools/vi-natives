---
ns: PLAYER
aliases: ["_SPECIAL_ABILITY_SET_DISABLED"]
confidence: rage.tools exe-ghidra-medium
---
## _SPECIAL_ABILITY_DEACTIVATE

```c
// 0x10FE878A519C8447
void _SPECIAL_ABILITY_DEACTIVATE(Ped p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04509250",
 "calls": 232,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Same ability slot lookup, calls vfunc +0x80(slot, bool, 0); every call site guards it with IS_SPECIAL_ABILITY_ACTIVE(ped, slot) and passes 1; official GTA V name in window, sorts after SPECIAL_ABILITY_ACTIVATE."
}
```
