---
ns: SCRIPT
aliases: ["VI_GET_SCRIPT_VEHICLE_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_VEHICLE

```c
// 0xEB4FCC8E8A932C82
Entity _TAG_GET_VEHICLE(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467B80",
 "calls": 36024,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "FUN_14196aef0: current script context (TLS+0x11b4) -> name-hash map at mgr+0x13050 -> index -> FUN_141fbca90 entity handle (2 cells); 36k calls, results go to IS_PED_IN_VEHICLE(..., veh), SET_VEHICLE_ENGINE_ON, SET_VEHICLE_FORWARD_SPEED, TASK_WARP_PED_INTO_VEHICLE",
 "scripthook_vi_guess": "VI_GET_SCRIPT_VEHICLE_BY_NAME",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
