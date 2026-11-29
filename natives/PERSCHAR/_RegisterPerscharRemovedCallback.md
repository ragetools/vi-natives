---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _REGISTER_PERSCHAR_REMOVED_CALLBACK

```c
// 0xB31A695CA55825E5
void _REGISTER_PERSCHAR_REMOVED_CALLBACK(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8EC80",
 "calls": 23,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_REGISTER_PERSCHAR_REMOVED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate) -> void: as 0x0166 but appends to the second queue 0x1478aba30/34 (1459496a0); worldevents registers a handler here; which event is a guess, kept after 0x0166 by address"
}
```
