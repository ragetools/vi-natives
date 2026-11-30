---
ns: PED
aliases: ["_GET_CAN_PED_RELOAD"]
confidence: rage.tools estimate low
---
## _GET_BLOCKING_STATE_IS_IDLE

```c
// 0x0C76704333786CA0
BOOL _GET_BLOCKING_STATE_IS_IDLE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A822B0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_BLOCKING_STATE_IS_IDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Needs the ped's weapon inventory and weapon object, then returns 1417b34a0(ped,0,0,0)==1, a state read from a ped component (+0x60..+0x6C, 2 when absent). Story script polls it after CLEAR_PED_TASKS before moving on. Meaning of the state unknown."
}
```
