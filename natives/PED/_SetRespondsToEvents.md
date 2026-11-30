---
ns: PED
confidence: rage.tools estimate low
---
## _SET_RESPONDS_TO_EVENTS

```c
// 0x0309AB028BDB9FDC
void _SET_RESPONDS_TO_EVENTS(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB560",
 "calls": 79,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_RESPONDS_TO_EVENTS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdf5c0: ped component 0x3a, created only when setting true, bool stored at +0x220. Scripts set 1 on a ped before turning off its collision and visibility and blocking events; what the flag gates is unconfirmed."
}
```
