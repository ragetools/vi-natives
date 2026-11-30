---
ns: PLAYER
aliases: ["_SPECIAL_ABILITY_SET_ACTIVATE"]
confidence: rage.tools exe-ghidra-medium
---
## _SPECIAL_ABILITY_ACTIVATE

```c
// 0xD4EA5753445EBFF9
void _SPECIAL_ABILITY_ACTIVATE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045091D0",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Ped's special-ability manager slot +0x70+slot*8, calls its activate vfunc (+0x70); scripts call it after filling the meter for bullet time; official GTA V name in window, and sibling official IS_SPECIAL_ABILITY_ACTIVE also takes a ped here."
}
```
