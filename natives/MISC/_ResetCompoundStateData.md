---
ns: MISC
aliases: ["RESET_DISPATCH_IDEAL_SPAWN_DISTANCE"]
confidence: rage.tools estimate low
---
## _RESET_COMPOUND_STATE_DATA

```c
// 0x8CC2E8FC66770666
void _RESET_COMPOUND_STATE_DATA();
```

## Research
```json
{
 "rva": "0x03C11CE0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_RESET_COMPOUND_STATE_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "No args: 143c28d50 empties and frees the tables DAT_147bd1c58..c98 (swiss table at 1c78/1c80, preset table 1c6c/1c70) that 0x45A9 reads for compound state presets. One call from a virtual Method_8 in shared.cs."
}
```
