---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _IS_PERSISTENT_CHARACTER_IN_ACTIVITY

```c
// 0xCD0642905E055F22
BOOL _IS_PERSISTENT_CHARACTER_IN_ACTIVITY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1E70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PERSCHAR::_IS_PERSISTENT_CHARACTER_IN_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar info hash -> record +0x180 -> +0x38: +0xc0 != 0 && byte +0xcc; +0x180 is the running schedule; sorts after _IS_PERSISTENT_CHARACTER_DEAD"
}
```
