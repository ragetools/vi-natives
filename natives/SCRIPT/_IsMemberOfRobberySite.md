---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _IS_MEMBER_OF_ROBBERY_SITE

```c
// 0x7DE5578A4424564E
BOOL _IS_MEMBER_OF_ROBBERY_SITE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04469950",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_IS_MEMBER_OF_ROBBERY_SITE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, site hash, bool) -> bool; 14446c880 binary-searches the robbery site table DAT_14ab76980, then 142dfe0c0(site, ped) searches the site lists +0x160 and +0x60 for the ped; sorts IS_IPL_ACTIVE_HASH < x < IS_MODEL_IN_CDIMAGE"
}
```
