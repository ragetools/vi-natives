---
ns: STREAMING
aliases: ["_CLEAR_HANDOFF_FLAG_C"]
confidence: rage.tools estimate low
---
## _CLEAR_HALT_OUTRO

```c
// 0xD40E14D34DE9A5BE
void _CLEAR_HALT_OUTRO();
```

## Research
```json
{
 "rva": "0x0445CC30",
 "calls": 8,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HALT_OUTRO",
 "estimate_confidence": "low",
 "estimate_evidence": "if a switch is in progress and the long-switch manager is active clears bit 0x80 of halt flags 1476d4a90; mission state machines call it once a condition holds"
}
```
