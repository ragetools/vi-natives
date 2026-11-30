---
ns: OBJECT
aliases: ["_IS_TRACKED_DOOR_OBSTRUCTED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_STUCK_DOOR

```c
// 0xB6A97E8EE814A32A
BOOL _IS_STUCK_DOOR(Any doorId);
```

## Parameters
* **doorId**:

## Return value

## Research
```json
{
 "rva": "0x03CD4B20",
 "calls": 65,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Door record byte +0x36 bit 5 (flag 0x200000 of +0x34), the twin of 0xAFA6; scripts carry 0x200000 into the door-state flags they set when it is true and skip closing the door; meaning guessed | third blind reading agrees: _IS_STUCK_DOOR"
}
```
