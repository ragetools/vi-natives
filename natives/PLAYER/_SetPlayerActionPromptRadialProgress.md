---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PLAYER_ACTION_PROMPT_RADIAL_PROGRESS

```c
// 0x6835F9ADE2D4DF71
void _SET_PLAYER_ACTION_PROMPT_RADIAL_PROGRESS(int action, BOOL enable, float value, BOOL show, float progress);
```

## Parameters
* **action**:
* **enable**:
* **value**:
* **show**:
* **progress**:

## Research
```json
{
 "rva": "0x04507A00",
 "calls": 11,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "FUN_1445110b0 writes +0x93c bool, +0x940, +0x944 bool, +0x948 float on the action while its state holds; scripts pass (1,0,1,phase) from the stick angle (atan2 of control normals) | third blind reading agrees: _SET_PLAYER_ACTION_PROGRESS"
}
```
