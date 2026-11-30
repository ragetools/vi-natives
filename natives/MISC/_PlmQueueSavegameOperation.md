---
ns: MISC
aliases: ["_QUEUE_SAVEGAME_OPERATION"]
confidence: rage.tools estimate low
---
## _PLM_QUEUE_SAVEGAME_OPERATION

```c
// 0x25B9A814D864F969
BOOL _PLM_QUEUE_SAVEGAME_OPERATION(int p0);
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
 "estimate": "MISC::_PLM_QUEUE_SAVEGAME_OPERATION",
 "estimate_confidence": "low",
 "estimate_evidence": "slot>1 refused; sets flag 0x1478b2678[slot], inits op record 0x1478b26c0/e0 (type 1) and queues it on the 24-entry queue; third-party dump calls it QUEUE_SAVEGAME_OPERATION but Q sorts after POPULATE_NOW; scripts call (0),(1) e.g. after milestones"
}
```
