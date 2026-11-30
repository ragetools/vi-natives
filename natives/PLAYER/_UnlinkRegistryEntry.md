---
ns: PLAYER
aliases: ["_UNREGISTER_FOCUS_POINT"]
confidence: rage.tools estimate low
---
## _UNLINK_REGISTRY_ENTRY

```c
// 0xD5763288B2950DA6
void _UNLINK_REGISTRY_ENTRY(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A370",
 "calls": 39,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_UNLINK_REGISTRY_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_140ae5d10(&id): under lock 0x1478b1a40 finds id in the sorted 0x1c-byte registry DAT_1478b1a68 and removes it, notifying the local player when its flag is 1; scripts call it in cleanup on ids from 0x11FC, next to 0x0F47."
}
```
