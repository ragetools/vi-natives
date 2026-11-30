---
ns: OBJECT
aliases: ["_IS_A_DOOR_ID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _HAS_DOOR_BEEN_REGISTERED

```c
// 0xFE4F0AC3A113154B
BOOL _HAS_DOOR_BEEN_REGISTERED(Any doorId);
```

## Parameters
* **doorId**:

## Return value

## Research
```json
{
 "rva": "0x03CD37E0",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Looks the 64-bit door id up in the door map (FUN_140686700) and returns id != 0 as decompiled; scripts gate door flag/open-ratio calls on it with a door from _GET_DOOR_FROM_HASH. | third blind reading agrees: _HAS_DOOR_BEEN_REGISTERED"
}
```
