---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _IS_AMBIENT_CHARACTER_AVAILABLE

```c
// 0x941D764977A4B9B6
BOOL _IS_AMBIENT_CHARACTER_AVAILABLE(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF330",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PERSCHAR::_IS_AMBIENT_CHARACTER_AVAILABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar info hash -> !(record byte +0x1a0); the bracket (after _IS_AI_DECISION_FLAG_SET, before IS_ANY_HOSTILE_PED_NEAR_POINT) forces IS_A[I-N]; family word is the earlier estimate"
}
```
