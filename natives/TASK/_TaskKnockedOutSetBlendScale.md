---
ns: TASK
aliases: ["_TASK_KNOCKED_OUT_SET_TUNING", "_TASK_KNOCKED_OUT_SET_COOLDOWN"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_KNOCKED_OUT_SET_BLEND_SCALE

```c
// 0x3CE6C12574E0209C
void _TASK_KNOCKED_OUT_SET_BLEND_SCALE(Ped p0, float value);
```

## Parameters
* **p0**:
* **value**:

## Research
```json
{
 "rva": "0x044C6F50",
 "calls": 26,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves a ped and writes a float (+0x134) into a ped component; scripts call it with 0 in the same blocks as TASK_KNOCKED_OUT and its SET_DURATION. | third blind reading agrees: _TASK_KNOCKED_OUT_SET_BLEND_DURATION"
}
```
