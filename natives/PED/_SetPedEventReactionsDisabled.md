---
ns: PED
aliases: ["_SET_PED_DECISION_MAKER_FLAG"]
confidence: rage.tools estimate low
---
## _SET_PED_EVENT_REACTIONS_DISABLED

```c
// 0xCA1DD9726ADFE8A4
void _SET_PED_EVENT_REACTIONS_DISABLED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15A50",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_EVENT_REACTIONS_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "sets bit 0 of +0xd48 of the ped's decision-maker component (144fdf400); scripts toggle it beside _SUPPRESS_PED_EVENT_TYPE, SET_PED_CONFIG_FLAG 113 and _SET_DECISION_MAKER_OVERRIDE; flag meaning unknown"
}
```
