---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_SCENARIO_EXIT_BLEND

```c
// 0x58A5FA329C21404B
void _SET_PED_SCENARIO_EXIT_BLEND(Ped p0, float value);
```

## Parameters
* **p0**:
* **value**:

## Research
```json
{
 "rva": "0x04462270",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Ped component shared with SET_PED_SHOULD_PLAY_*_SCENARIO_EXIT: writes float +0x12c and sets override bit 0 of +0x130; scripts pass 0/0.25 next to TASK_INTIMIDATED and combat scenario exits; field meaning guessed | blind second reading: _SET_PED_SCENARIO_EXIT_BLEND_DURATION"
}
```
