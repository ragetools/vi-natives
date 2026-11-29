---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_ROBBERY_SITE_ENTITIES_AS_THREATS

```c
// 0x03ED278E087DC09F
void _SET_ROBBERY_SITE_ENTITIES_AS_THREATS(unsigned int p0, Any* p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04469B50",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_ROBBERY_SITE_ENTITIES_AS_THREATS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (site hash, entity array or null, bool); 14446c280 copies the 2-cell handles and queues job 14446c4c0: site from DAT_14ab76980, no list -> every entity in site +0xf0, else each ped; 142dfe2a0(site, entity, bool) links it to each site member (141d45140) and marks it 0x2000 in site +0x438; robberbankjob calls it on three sites, moneypartyhard with a hidden frozen ped; sorts before SE"
}
```
