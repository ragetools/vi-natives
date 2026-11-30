---
ns: PED
aliases: ["_REQUEST_PED_DETACH_ALL_PROPS"]
confidence: rage.tools estimate low
---
## _REQUEST_PED_ALL_PROPS_VISIBILITY

```c
// 0x4C1B2FDA9FA72AB4
void _REQUEST_PED_ALL_PROPS_VISIBILITY(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C119D0",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_PED_ALL_PROPS_VISIBILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "For each of up to 6 objects attached to the ped: if held by the ped's task set ped comp +0x53 bit 0x40, else 141bd34a0(obj comp, BOOL, 2 = script module). Scripts pass (PLAYER_PED_ID, 0) and undo with 0xCAFC; visibility reading guessed."
}
```
