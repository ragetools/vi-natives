---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _REGISTER_PERSCHAR_ADDED_CALLBACK

```c
// 0x01668BE528FB3042
void _REGISTER_PERSCHAR_ADDED_CALLBACK(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8EBD0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_REGISTER_PERSCHAR_ADDED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate) -> void: script-heap object check, then 145949870 appends the callback to the queue at 0x1478aba20/24/28 of the persistent-character table DAT_1478aba10; callbacks take (self, int id, var); which event fires it is a guess"
}
```
