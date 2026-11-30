---
ns: PED
aliases: ["_REMOVE_CALLBACK_FROM_PED"]
confidence: rage.tools estimate low
---
## _REMOVE_GAME_EVENT_CALLBACK_FROM_PED

```c
// 0x30F42CC01F24E325
void _REMOVE_GAME_EVENT_CALLBACK_FROM_PED(Ped p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3EA0",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_GAME_EVENT_CALLBACK_FROM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "ped comp 144e6ea40 +0x40 -> 141bed900(handle): unregisters via 140ac7480 (shared with TASK_REACT) twice; handle comes from 0xD0524070845C8EA8(ped, hash, delegate); scripts clear the stored handle after"
}
```
