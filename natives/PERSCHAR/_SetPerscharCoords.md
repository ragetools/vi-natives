---
ns: PERSCHAR
aliases: ["_SET_PERSCHAR_JUMP_TO_COORDS"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PERSCHAR_COORDS

```c
// 0x28F4896160DE2579
void _SET_PERSCHAR_COORDS(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDAD20",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Resolves the perschar (60-native resolver), and when every coordinate magnitude is below 100000 stores a position request on its runtime object (FUN_140e8fec0, type 6). One call with coords read from a script transform. | blind second reading: _SET_PERSCHAR_HOME_COORDS"
}
```
