---
ns: OBJECT
aliases: ["_IS_PLAYER_NEAR_DOOR"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PED_USING_DOOR

```c
// 0xAFA6B4522B4C26F0
BOOL _IS_PED_USING_DOOR(Any doorId);
```

## Parameters
* **doorId**:

## Return value

## Research
```json
{
 "rva": "0x03CD47B0",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Door record (140686700) byte +0x36 bit 4 (flag 0x100000 of +0x34); scripts close an open door with _SET_DOOR_OPEN_RATIO 0 only when neither this nor 0xB6A9 (0x200000) is set; meaning guessed | third blind reading agrees: _IS_PED_USING_DOOR"
}
```
