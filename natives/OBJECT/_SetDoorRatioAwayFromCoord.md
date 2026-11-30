---
ns: OBJECT
aliases: ["_SET_DOOR_RATIO_FROM_COORD"]
confidence: rage.tools estimate low
---
## _SET_DOOR_RATIO_AWAY_FROM_COORD

```c
// 0x3A20BEF482A4EB87
void _SET_DOOR_RATIO_AWAY_FROM_COORD(Any p0, float p1, BOOL p2, Vector3 p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03CD6EB0",
 "calls": 13,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_RATIO_AWAY_FROM_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "_SET_DOOR_OPEN_RATIO core with ratio clamped [-1,1] to +0xEE/+0xF0, mode byte 6 and a Vector3 at +0xF4; pairs with mode 4 (0x7474) in the script door helper; called with the player's coords to open doors. Away/towards is a guess."
}
```
