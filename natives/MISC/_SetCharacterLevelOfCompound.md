---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_CHARACTER_LEVEL_OF_COMPOUND

```c
// 0x31786E57AA97969D
void _SET_CHARACTER_LEVEL_OF_COMPOUND(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C12B10",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(compound hash, character 0 jason/1 lucia, byte): thunk_FUN_142afb1c0 raises compound record (142af9690) byte +0x5c (jason) or +0x5d (lucia) only above the current value read by FUN_142afb200; scripts map _GET_PLAYER_CHARACTER_HASH 0x072B3FF4->0, 0xD058819F->1 and pass 1..3 or the level read by 0x480B3D4C08C4EA8E (the getter at 0x3c08f20, GET_C.. range); noun LEVEL a guess; bracket _SET_CARRIABLE_"
}
```
