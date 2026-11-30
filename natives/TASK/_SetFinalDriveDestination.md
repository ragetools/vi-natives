---
ns: TASK
confidence: rage.tools exe-ghidra-medium
---
## _SET_FINAL_DRIVE_DESTINATION

```c
// 0xC2E08EC7A087E958
void _SET_FINAL_DRIVE_DESTINATION(Vehicle p0, Vector3 coords);
```

## Parameters
* **p0**:
* **coords**:

## Research
```json
{
 "rva": "0x044C3060",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Vehicle AI component task tree: active driving task gets a new target vector (+0x100 helper shared with drive tasks); scripts call it with a new coord after SET_DRIVE_TASK_DRIVING_STYLE while task 205 (drive to destination) is running",
 "estimate": "TASK::_SET_FINAL_DRIVE_DESTINATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, vector) -> FUN_1420f42e0 (Ghidra I/O error twice, not read); scripts call it with a new coord right after SET_DRIVE_TASK_DRIVING_STYLE while GET_SCRIPT_TASK_STATUS(ped, 205) runs; sorts between _SET_ENTITY_LIGHTS_OFF and SET_FLEEING_VEHICLES_USE_SWITCHED_OFF_NODES (both context guesses); name a guess"
}
```
