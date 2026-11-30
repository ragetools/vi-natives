---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _REGISTER_PERSCHAR_ADDED_CALLBACK

```c
// 0x01668BE528FB3042
void _REGISTER_PERSCHAR_ADDED_CALLBACK(Any p0);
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
 "estimate_evidence": "takes a script delegate (heap-checked), 145949870 appends it with the game time to the callback queue 0x1478aba20 of the persistent-character table 0x1478aba10; scripts register it beside EVENT_PERSCHAR_PED_SPAWNED handlers; event kind is a guess"
}
```
