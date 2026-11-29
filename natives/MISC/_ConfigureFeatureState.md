---
ns: MISC
confidence: rage.tools estimate low
---
## _CONFIGURE_FEATURE_STATE

```c
// 0x08C4045CB9167622
void _CONFIGURE_FEATURE_STATE(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044BD980",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_CONFIGURE_FEATURE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (value, id, bool); 1426374b0 under lock 0x1476d0288: same per-id record as 0xD317566F3DD50699, stores (value, bool) at +4/+8 and posts message 0x51501CF7; shared toggles it with p0->f_164 bit 8; sorts CLOSE_SEQUENCE_TASK < x < _CUFF_PED"
}
```
