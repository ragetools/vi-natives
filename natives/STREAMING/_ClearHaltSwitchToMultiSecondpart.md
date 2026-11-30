---
ns: STREAMING
aliases: ["_CLEAR_HANDOFF_FLAG_E"]
confidence: rage.tools estimate low
---
## _CLEAR_HALT_SWITCH_TO_MULTI_SECONDPART

```c
// 0xCDF4D1D82322E8B4
void _CLEAR_HALT_SWITCH_TO_MULTI_SECONDPART();
```

## Research
```json
{
 "rva": "0x0445CCB0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "STREAMING::_CLEAR_HALT_SWITCH_TO_MULTI_SECONDPART",
 "estimate_confidence": "low",
 "estimate_evidence": "if a switch is in progress and the multi-switch manager is active clears bit 0x1 of 1476d4c40; story000 calls it when IS_SWITCH_TO_MULTI_FIRSTPART_FINISHED"
}
```
