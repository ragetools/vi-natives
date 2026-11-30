---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ENABLE_GROUP_FOLLOW

```c
// 0x4E6F915D5756A313
void _SET_ENABLE_GROUP_FOLLOW(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6AB0",
 "calls": 49,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves a group and loops its member slots (+0x40 step 0xC0), setting bit1 of +0x10 in each member's group component to !toggle, the per-ped bit 0x5191 sets directly; scripts pass the player's group, 0 then 1 by interior. | blind second reading: _SET_ENABLE_GROUP_FOLLOW"
}
```
