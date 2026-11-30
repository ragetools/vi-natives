---
ns: MISC
aliases: ["_SHOULD_USE_SAVE_SLOT"]
confidence: rage.tools estimate low
---
## _SLOT_HAS_VALID_SAVEGAME

```c
// 0xAF10CDDE830690ED
BOOL _SLOT_HAS_VALID_SAVEGAME(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E92500",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_SLOT_HAS_VALID_SAVEGAME",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns 0 for slot > 1, else a per-slot byte at 0x1478b2678 for the mapped save state; scripts queue _QUEUE_SAVEGAME_OPERATION(slot) when it is false. Sorts after 0xBD00 and before _START_SCRIPT_TIMER."
}
```
