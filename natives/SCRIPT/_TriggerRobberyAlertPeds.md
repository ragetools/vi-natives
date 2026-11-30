---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TRIGGER_ROBBERY_ALERT_PEDS

```c
// 0x7D3B78487CB9A23B
void _TRIGGER_ROBBERY_ALERT_PEDS(Hash p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A640",
 "calls": 52,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_TRIGGER_ROBBERY_ALERT_PEDS",
 "estimate_confidence": "low",
 "estimate_evidence": "site by hash in DAT_14ab76980, copies a script array of ped refs onto the site; scripts pass [PLAYER_PED_ID] before TASK_COMBAT_PED/rel group enemy, i.e. the site turns on those peds"
}
```
