---
ns: SCRIPT
aliases: ["_TAG_SPAWN"]
confidence: rage.tools estimate low
---
## _TAG_UPDATE_SCOPE

```c
// 0xB3B3ABAD40F11A62
void _TAG_UPDATE_SCOPE(Hash p0, Hash p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04468850",
 "calls": 332,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_UPDATE_SCOPE",
 "estimate_confidence": "low",
 "estimate_evidence": "(tag, scope hash, option bytes) -> 14446d830 -> 142a05900(registry, tag, scope, thread, options, 0, 0); synchronous form of 8BA8; scripts call it on a tag whose vehicle handle they already hold, then keep using it, so not a spawn"
}
```
