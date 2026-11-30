---
ns: PAD
aliases: ["_SKIP_STARTUP_WAIT"]
confidence: rage.tools estimate low
---
## _SHUTDOWN_PC_SCRIPTED_CONTROLS

```c
// 0xBD005E57FD17BD69
void _SHUTDOWN_PC_SCRIPTED_CONTROLS();
```

## Research
```json
{
 "rva": "0x03E924C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PAD::_SHUTDOWN_PC_SCRIPTED_CONTROLS",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets global flag 0x1498f78a0 = 1, which gates the wait step of a startup state machine; shared calls it in cleanup just before clearing the callback with 0x0A448C7B(0). Name is a guess."
}
```
