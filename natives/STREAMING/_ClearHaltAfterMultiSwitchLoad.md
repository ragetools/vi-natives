---
ns: STREAMING
aliases: ["_CLEAR_HALT_ALT_PLAYER_SWITCH_STAGE"]
confidence: rage.tools estimate low
---
## _CLEAR_HALT_AFTER_MULTI_SWITCH_LOAD

```c
// 0x05E8F916B13E5B9F
void _CLEAR_HALT_AFTER_MULTI_SWITCH_LOAD();
```

## Research
```json
{
 "rva": "0x0445CB30",
 "calls": 19,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HALT_AFTER_MULTI_SWITCH_LOAD",
 "estimate_confidence": "low",
 "estimate_evidence": "if a player switch is in progress (1451ed070) and the multi-switch manager is active (byte 1476d4c38) clears bit 0x4 of its halt flags 1476d4c40; scripts call it once a load finishes"
}
```
