---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_KEEP_ACTIVE

```c
// 0x98EC55ADF4C56654
void _SET_PERSCHAR_KEEP_ACTIVE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDAD90",
 "calls": 22,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_KEEP_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar): resolver FUN_140445600, sub-object FUN_141ad7a40(rec+0x50) (created lazily at +0x158), FUN_141a14d20(obj,1) sets obj+0x13 with a timestamp at +0x14/+0x18 (FUN_141a14d40), and obj+0x12 only when obj+0x20->+0x113==1; always called right after _CREATE_PERSISTENT_CHARACTER/_IS_PERSISTENT_CHARACTER_VALID together with 0xA21A; flag meaning unknown; sorts after 0x74F8 and befo"
}
```
