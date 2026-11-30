---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _FORCE_RESET_ROBBERY_SITE

```c
// 0xEF59D745E01C1081
void _FORCE_RESET_ROBBERY_SITE(Hash p0, BOOL p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04468D70",
 "calls": 67,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "SCRIPT::_FORCE_RESET_ROBBERY_SITE",
 "estimate_confidence": "low",
 "estimate_evidence": "14446d430: hash 0 resets every active entry of the robbery site list DAT_14ab767f0; else finds the site in table DAT_14ab76980 and resets it (doors, area at +0x1a0 radius +0x1d0) under three bools; used by robbery/shop programs"
}
```
