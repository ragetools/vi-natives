---
ns: STREAMING
aliases: ["_CLEAR_HANDOFF_FLAG_A"]
confidence: rage.tools estimate low
---
## _CLEAR_HALT_DESCENT

```c
// 0x92EB55352A36EB37
void _CLEAR_HALT_DESCENT();
```

## Research
```json
{
 "rva": "0x0445CBB0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HALT_DESCENT",
 "estimate_confidence": "low",
 "estimate_evidence": "if a switch is in progress and the long-switch manager is active clears bit 0x100 of halt flags 1476d4a90; called after LOAD_SCENE_STOP and CLEAR_POP_CONTROL_SPHERE"
}
```
