---
ns: SCRIPT
aliases: ["_SET_ROBBERY_SITE_ENTITIES_AS_THREATS"]
confidence: rage.tools estimate low
---
## _LINK_ENTITIES_TO_ROBBERY_SITE

```c
// 0x03ED278E087DC09F
void _LINK_ENTITIES_TO_ROBBERY_SITE(Hash p0, Any p1, BOOL p2);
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
 "estimate": "SCRIPT::_LINK_ENTITIES_TO_ROBBERY_SITE",
 "estimate_confidence": "low",
 "estimate_evidence": "14446c280 copies the 2-cell handles and queues job 14446c4c0: site from DAT_14ab76980, no list -> every entity in site +0xf0, else each; 142dfe2a0 links it to each site member and marks 0x2000 in site +0x438; robberbankjob, moneypartyhard"
}
```
