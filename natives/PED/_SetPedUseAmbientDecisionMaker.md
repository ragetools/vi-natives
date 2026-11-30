---
ns: PED
aliases: ["_SET_PED_KEEP_SCENARIO_STATE"]
confidence: rage.tools estimate low
---
## _SET_PED_USE_AMBIENT_DECISION_MAKER

```c
// 0x7D90D2B4E5F7B682
void _SET_PED_USE_AMBIENT_DECISION_MAKER(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB9A0",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_USE_AMBIENT_DECISION_MAKER",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdf3c0 stores the bool at +0x18c of ped component 0x40; on a derived change it sets decision maker 0x6F5695AC or 0xF5C1F82C at +0x6860 or clears it. Scripts set 0 before making a ped aggressive in combat."
}
```
