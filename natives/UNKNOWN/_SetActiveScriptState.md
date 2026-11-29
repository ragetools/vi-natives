---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _SET_ACTIVE_SCRIPT_STATE

```c
// 0x6DE2136BE44ECB8C
void _SET_ACTIVE_SCRIPT_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8C1F0",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "UNKNOWN::_SET_ACTIVE_SCRIPT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int): current thread (144f61f00/144f61f30, +0x398==1, +0x344!=7), its 16-byte id +0x410 keys map DAT_14a922d10 (records pool DAT_14a922ec8); writes record+0x44 = value; intro scripts set 3 and later 0; what reads +0x44 not found"
}
```
