---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _GIVE_PED_GETUP_OVERRIDE

```c
// 0x24871E0CADE84849
void _GIVE_PED_GETUP_OVERRIDE(Ped p0, int flags, Hash getupSet, Hash direction, float blendIn);
```

## Parameters
* **p0**:
* **flags**:
* **getupSet**:
* **direction**:
* **blendIn**:

## Research
```json
{
 "rva": "0x044BF7B0",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "FUN_1444f4c80: ped check, looks up (set hash, direction hash) in a getup map (0x110-byte buckets), FUN_1430455d0 applies it with blend; scripts pass getup@...to_prone@cuffed / 'front' / 0.125 right after CLEAR_PED_TASKS | blind second reading: _GIVE_PED_GETUP_ANIM"
}
```
