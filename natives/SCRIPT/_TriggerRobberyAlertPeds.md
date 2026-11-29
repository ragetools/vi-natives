---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TRIGGER_ROBBERY_ALERT_PEDS

```c
// 0x7D3B78487CB9A23B
void _TRIGGER_ROBBERY_ALERT_PEDS(unsigned int p0, Any* p1);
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
 "estimate_evidence": "confidence:low: 14446ac00: site by hash in DAT_14ab76980, takes a script array of peds (TAG_GET_PED results) and stores/updates them on the site; operation inside not read"
}
```
