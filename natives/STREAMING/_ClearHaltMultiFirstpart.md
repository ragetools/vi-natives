---
ns: STREAMING
aliases: ["_CLEAR_HANDOFF_FLAG_B"]
confidence: rage.tools estimate low
---
## _CLEAR_HALT_MULTI_FIRSTPART

```c
// 0x4820097651A478B6
void _CLEAR_HALT_MULTI_FIRSTPART();
```

## Research
```json
{
 "rva": "0x0445CBF0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HALT_MULTI_FIRSTPART",
 "estimate_confidence": "low",
 "estimate_evidence": "if a switch is in progress and the multi-switch manager (1476d4c38, shared with IS_SWITCH_TO_MULTI_FIRSTPART_FINISHED) is active clears bit 0x2 of 1476d4c40; story000"
}
```
