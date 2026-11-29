---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_DOOR_FLAGS_REQUEST

```c
// 0xADC134C21B0AB75D
void _CLEAR_DOOR_FLAGS_REQUEST(Any p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCE120",
 "calls": 809,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "exact inverse of shipped _REQUEST_DOOR_FLAGS (0x3952): that one writes {mask,values} at door +0x40+(7+bool)*8 and records the owner script at +0xd8 (level 7) / +0xd4 (level 8) via 0x141360120; this one calls 0x141219100(door, 7+bool), which zeroes the same +0x40+(7+bool)*8 slot and the same +0xd8/+0xd4 owner, then refreshes the door; door from _GET_DOOR_FROM_HASH (392 uses); handler 0x3cce120 sits"
}
```
