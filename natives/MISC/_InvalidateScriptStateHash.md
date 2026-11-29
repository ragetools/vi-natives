---
ns: MISC
confidence: rage.tools estimate low
---
## _INVALIDATE_SCRIPT_STATE_HASH

```c
// 0x72B00F2F7F2ACB0B
void _INVALIDATE_SCRIPT_STATE_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BCF260",
 "calls": 103,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_INVALIDATE_SCRIPT_STATE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_141dc53d0(DAT_14a9ec928,0,hash,null,0) keyed by the calling thread (FUN_144f61e80) and the hash; called once behind a global bit before a delegate is registered; INSTANTLY_FILL_PED_POPULATION..IS_ANY_HOSTILE_PED_NEAR_POINT; purpose unclear"
}
```
