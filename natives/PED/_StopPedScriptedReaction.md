---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _STOP_PED_SCRIPTED_REACTION

```c
// 0x16CFD25ABCDDB94E
void _STOP_PED_SCRIPTED_REACTION(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A95980",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Ends the ped component started by 0x0C19 (clears its bit 11 and notifies) and clears bit 2 of component +0x4c; scripts call it on the player in the same programs where 0x0C19 starts it. | blind second reading: _STOP_PED_SCRIPTED_MODE"
}
```
