---
ns: MISC
aliases: ["REPLAY_SYSTEM_HAS_REQUESTED_A_SCRIPT_CLEANUP"]
confidence: rage.tools estimate low
---
## _REQUEST_AUTO_SAVE

```c
// 0x84760FFBBA83E5AF
BOOL _REQUEST_AUTO_SAVE();
```

## Return value

## Research
```json
{
 "rva": "0x04460FB0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_REQUEST_AUTO_SAVE",
 "estimate_confidence": "low",
 "estimate_evidence": "Unless flag 149df77c0 is set or operation 1478b2688 is already queued, resets it and pushes it into the 24-slot savegame operation ring; returns whether queued; shared.cs Task<bool> method"
}
```
