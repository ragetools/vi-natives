---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TRIGGER_ROBBERY_CALM_PEDS

```c
// 0xB01C41F816321FF0
void _TRIGGER_ROBBERY_CALM_PEDS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0446A690",
 "calls": 21,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_TRIGGER_ROBBERY_CALM_PEDS",
 "estimate_confidence": "low",
 "estimate_evidence": "site by hash: applies 0x11F803DE to every ped in site +0xf0/+0xf8, sets entry flag 0x2000, site state +0x18c = 1 and notifies; called on cleanup before SET_BLOCKING_OF_NON_TEMPORARY_EVENTS(ped,0)"
}
```
