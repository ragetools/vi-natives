---
ns: MOBILE
confidence: rage.tools estimate low
---
## _SET_MOBILE_PHONE_MODE_FOR_PED

```c
// 0xFB2F78A04FC0C8EE
void _SET_MOBILE_PHONE_MODE_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17990",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MOBILE::_SET_MOBILE_PHONE_MODE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> phone component (145245a70, the one 0xC0E4 and 0x5401 write) +0x90 = arg clamped to 0..2; callers toggle 1 and 2 and reset 0 on PLAYER_PED_ID; the bracket is not ordered here"
}
```
