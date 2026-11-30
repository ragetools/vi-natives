---
ns: TASK
aliases: ["_EXIT_PED_SCENARIO_TOWARDS_COORD"]
confidence: rage.tools exe-ghidra-medium
---
## _END_PED_SCENARIO_TOWARDS_COORD

```c
// 0x6F9534D741E19A55
void _END_PED_SCENARIO_TOWARDS_COORD(Ped p0, BOOL immediately, Vector3 coords);
```

## Parameters
* **p0**:
* **immediately**:
* **coords**:

## Research
```json
{
 "rva": "0x044BDE00",
 "calls": 183,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "ped must be in scenario state (+0xe8&0x380000==0x180000); builds an exit request with optional coords (FLT_MAX = none) and type 0x1c (bool) or 0x27; scripts call it when IS_PED_ACTIVE_IN_SCENARIO, else CLEAR_SCRIPT_TASK",
 "estimate": "TASK::_EXIT_PED_SCENARIO_TOWARDS_COORD",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among CLOSE_SEQUENCE_TASK < CUFF_PED < DOES_BLIP_EXIST < DOES_STREAMED_TXD_EXIST < EXIT_PED_SCENARIO_TOWARDS_COORD < EVALUATE_PED_CARRIABLE_STRUGGLE_AVAILABLE < GET_ACTIVE_VEHICLE_MISSION_TYPE < GET_WAYPOINT_COORDS < GET_BLIP_COORDS; FUN_145e536b0(ped, bool, vector): checks ped class bits (0xe8 & 0x380000) == 0x180000, optional coord (FLT_MAX = none), raises event 0"
}
```
