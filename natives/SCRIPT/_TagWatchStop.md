---
ns: SCRIPT
aliases: ["_TAG_UNREGISTER_STATE_CALLBACK"]
confidence: rage.tools estimate low
---
## _TAG_WATCH_STOP

```c
// 0x093061ED44F74207
void _TAG_WATCH_STOP();
```

## Research
```json
{
 "rva": "0x044688F0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_WATCH_STOP",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> 14446d810 on the same object 0x147453b90 as EC04: if active, notifies the owning thread (+0x1588), clears the active flag and frees the delegate (14139b390); one call in gamemodes cleanup; stop half of EC04"
}
```
