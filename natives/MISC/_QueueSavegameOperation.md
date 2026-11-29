---
ns: MISC
confidence: rage.tools estimate medium
---
## _QUEUE_SAVEGAME_OPERATION

```c
// 0x25B9A814D864F969
BOOL _QUEUE_SAVEGAME_OPERATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8EB30",
 "calls": 183,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_QUEUE_SAVEGAME_OPERATION",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among LOG10 < NUM_CRIMES_SUPPRESSED < PAUSE_SCRIPT_TIMER < PIN_INTERIOR_IN_MEMORY < QUEUE_SAVEGAME_OPERATION < POPULATE_NOW < REGISTER_SCRIPT_TIMER < RELEASE_OUTFIT_COLLECTION < REMOVE_DISPATCH_SPAWN_BLOCKING_AREA; "
}
```
