---
ns: CAMERA
aliases: ["IS_IN_FULL_FIRST_PERSON_MODE"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_IN_FULL_FIRST_PERSON_MODE

```c
// 0x6BA55EF6A2A154F5
BOOL _IS_IN_FULL_FIRST_PERSON_MODE();
```

## Return value

## Research
```json
{
 "rva": "0x03CD4350",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Gameplay camera director (same lookup as _IS_IN_GAMEPLAY_CAM_VIEW_MODE) +0x98 == 2 or byte +0xd4; scripts reset gameplay cam heading/pitch when set and skip phone/vehicle-budget work; mode meaning guessed | blind second reading: _IS_IN_FIRST_PERSON_VIEW_MODE"
}
```
