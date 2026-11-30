---
ns: STREAMING
aliases: ["_CLEAR_HANDOFF_FLAG_D"]
confidence: rage.tools estimate low
---
## _CLEAR_HALT_PAN

```c
// 0x444D4E68C11F28C9
void _CLEAR_HALT_PAN();
```

## Research
```json
{
 "rva": "0x0445CC70",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HALT_PAN",
 "estimate_confidence": "low",
 "estimate_evidence": "if a switch is in progress and the long-switch manager is active clears bit 0x20 of halt flags 1476d4a90; called when IS_PLAYER_SWITCH_IN_PROGRESS and GET_PLAYER_SWITCH_TYPE()==1 (long)"
}
```
