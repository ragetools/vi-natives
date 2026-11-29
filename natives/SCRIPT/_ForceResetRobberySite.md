---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _FORCE_RESET_ROBBERY_SITE

```c
// 0xEF59D745E01C1081
void _FORCE_RESET_ROBBERY_SITE(unsigned int p0, BOOL p1, BOOL p2, BOOL p3);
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
 "estimate_evidence": "confidence:low: 14446d430: hash 0 -> 142dd4990 resets every active entry of list DAT_14ab767f0 (count DAT_14ab76970); else 1418c7190 finds the site by hash in table DAT_14ab76980 (doors via 140686700, position +0x1a0, radius +0x1d0) with 3 bools; robbery/shop table (programs robberbankjob, conveniencestoregator, motel*); verb guessed"
}
```
