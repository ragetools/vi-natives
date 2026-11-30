---
ns: OBJECT
aliases: ["_GET_DESTRUCTIBLE_PART_HEALTH"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_DRIVE_ARTICULATED_JOINT_MAX_SPEED

```c
// 0xF7ADED1969731342
float _GET_DRIVE_ARTICULATED_JOINT_MAX_SPEED(Entity p0, int joint);
```

## Parameters
* **p0**:
* **joint**:

## Return value

## Research
```json
{
 "rva": "0x044FF080",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Same joint check as _LATCH_OBJECT_JOINT then reads a float at +0x188 of the drive record shared with _GET_DRIVE_ARTICULATED_JOINT_SPEED_STRENGTH; script copies it into the matching setter. Exact field guessed. | third blind reading agrees: _GET_DRIVE_ARTICULATED_JOINT_MAX_FORCE"
}
```
