---
ns: MISC
aliases: ["_BROADCAST_SCRIPT_EXIT_BY_GUID"]
confidence: rage.tools estimate low
---
## _BUMP_GUID_REQUEST

```c
// 0x2BAF357063FBEB02
void _BUMP_GUID_REQUEST(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7F3B0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_BUMP_GUID_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(System.Guid): keys the guid in the script record map DAT_14a922d08/d10 and sets record +0x51 = 1, else 142b2fed0(key); gamemodes calls it in async methods before returning continue; switchscenes with a constant guid; meaning guessed"
}
```
