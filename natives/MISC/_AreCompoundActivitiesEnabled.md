---
ns: MISC
confidence: rage.tools estimate low
---
## _ARE_COMPOUND_ACTIVITIES_ENABLED

```c
// 0x1AD580815ED69C46
BOOL _ARE_COMPOUND_ACTIVITIES_ENABLED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C059E0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_ARE_COMPOUND_ACTIVITIES_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> bool: 142afb6a0 returns byte +0x90 of the compound runtime record (142ace490); sorts after D80E; meaning of the byte is a guess"
}
```
