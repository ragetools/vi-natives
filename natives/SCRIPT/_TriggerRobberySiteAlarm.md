---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TRIGGER_ROBBERY_SITE_ALARM

```c
// 0x458EBEB961382E0A
void _TRIGGER_ROBBERY_SITE_ALARM(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A810",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_TRIGGER_ROBBERY_SITE_ALARM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14446aa10: site by hash in DAT_14ab76980, ped may be null, then 142dfe5d0(site, ped); robberbankjob calls it with the site hash and returns; effect not read"
}
```
