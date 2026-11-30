---
ns: PLAYER
aliases: ["_ADD_PLAYER_INTERACTIVE_FOCUS_AT_COORDS"]
confidence: rage.tools exe-ghidra-medium
---
## _ADD_PLAYER_INTERACTIVE_FOCUS_TARGET_AT_COORDS

```c
// 0xB2320252A44A6C95
void _ADD_PLAYER_INTERACTIVE_FOCUS_TARGET_AT_COORDS(int p0, Vector3 p1, int p2, Vector3 p3, Entity p4, int p5, float p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044FE090",
 "calls": 31,
 "arg_cells": 10,
 "return_cells": 0,
 "evidence": "FUN_14451a930: coordinate focus adder with a hash but no shape/params object, same focus manager; must sort after the PRESET pair it follows, so _FOCUS_AT_COORDS broke the order; scripts pass GET_PLAYER_INDEX and a hash. Noun is a guess."
}
```
