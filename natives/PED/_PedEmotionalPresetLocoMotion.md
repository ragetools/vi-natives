---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _PED_EMOTIONAL_PRESET_LOCO_MOTION

```c
// 0xB74A8687554FAF25
void _PED_EMOTIONAL_PRESET_LOCO_MOTION(Ped p0, Hash preset, Ped targetPed, int duration, int flags);
```

## Parameters
* **p0**:
* **preset**:
* **targetPed**:
* **duration**:
* **flags**:

## Research
```json
{
 "rva": "0x04BD2F40",
 "calls": 585,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "Builds a request on component slot 0x25 (+0x10c4) with a preset hash, optional target ped and a timed duration, through helpers shared with TASK_REACT and TASK_TURN_PED_TO_FACE_COORD. 585 calls; the community name from the script dump, kept. | blind second reading: _PED_EMOTIONAL_PRESET_LOCO_MOTION"
}
```
