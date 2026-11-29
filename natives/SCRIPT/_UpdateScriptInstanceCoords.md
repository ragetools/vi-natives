---
ns: SCRIPT
aliases: ["UPDATE_TASK_SWEEP_AIM_POSITION"]
confidence: rage.tools estimate low
---
## _UPDATE_SCRIPT_INSTANCE_COORDS

```c
// 0x2018D503E01EC7B9
void _UPDATE_SCRIPT_INSTANCE_COORDS(Entity p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96C70",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "SCRIPT::_UPDATE_SCRIPT_INSTANCE_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, vec3) -> 145b3b7c0 keys the guid, finds the instance record in DAT_14a922d10 (14554fa30) and stores the vector at +0x30 (1456f42e0); gamemodes calls it with computed coords before 0x14DE",
 "scripthook_vi_guess": "UPDATE_TASK_SWEEP_AIM_POSITION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
