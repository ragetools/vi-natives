---
ns: TASK
aliases: ["_TASK_VEHICLE_IS_PARKING"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_VEHICLE_IS_AUTOPILOT_ACTIVE

```c
// 0xBCC93DCE29E0A883
BOOL _TASK_VEHICLE_IS_AUTOPILOT_ACTIVE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C9900",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "1444d8f20: CVehicle intelligence +0x78, looks up task type 0x1e2, the vehicle-only task 0xB79C starts; scripts test it together with 0xB3BF on the partner's vehicle (GET_VEHICLE_PED_IS_USING)",
 "estimate": "TASK::_TASK_VEHICLE_IS_PARKING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: 1444d8f20 resolves CVehicle (140d35050), intelligence 144fe39f0(+0x9c) +0x78, looks up task type 0x1e2 (144eb7510); 0xC6FC12853E50A12C reads the same task's state +0x250 (scripts compare 2/3/4); scripts test it with the sibling 0xB3BF (task 0x1ce) on GET_VEHICLE_PED_IS_USING in a drive/park flow; which task 0x1e2 is stays open, PARKING is a guess; sorts before 0x"
}
```
