---
ns: PHYSICS
aliases: ["_SCENE_OBJECT_IS_UPRIGHT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ROPE_IS_BROKEN

```c
// 0x54AFC416209EDBEC
BOOL _ROPE_IS_BROKEN(Entity rope);
```

## Parameters
* **rope**:

## Return value

## Research
```json
{
 "rva": "0x04461970",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Rope resolver (14447f6b0 shared with _ROPE_*), returns bit 5 of byte +0x2a2; discoverables latches a saved flag once it is true for each of two ropes; meaning of the bit guessed | third blind reading agrees: _ROPE_IS_BROKEN"
}
```
