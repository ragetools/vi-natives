---
ns: SCRIPT
aliases: ["_GET_NAMED_ROBBERY_SITE_LOOT_INFO"]
confidence: rage.tools estimate low
---
## _GET_NAMED_ROBBERY_SITE_LOCATION

```c
// 0xCE1480EC0FB9D9B8
BOOL _GET_NAMED_ROBBERY_SITE_LOCATION(int p0, int p1, int p2, BOOL p3, Any p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04469150",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_NAMED_ROBBERY_SITE_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "14446cfa0: maps 0x14ab76ba8 (site, when bool), 142e045e0(key) with parent chain +0x38, 142e04530(key2) offsets; writes out+8 int, +0xc/+0x10 two floats, +0x14/+0x15 bytes; story script shows a message when out.f_8 != 0"
}
```
