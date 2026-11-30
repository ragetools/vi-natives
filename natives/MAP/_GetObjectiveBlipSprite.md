---
ns: MAP
aliases: ["GET_PLAYER_CASH"]
confidence: rage.tools estimate low
---
## _GET_OBJECTIVE_BLIP_SPRITE

```c
// 0xA1A61CD4B04C12D2
int _GET_OBJECTIVE_BLIP_SPRITE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E86B30",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MAP::_GET_OBJECTIVE_BLIP_SPRITE",
 "estimate_confidence": "low",
 "estimate_evidence": "int key -> swiss-table map at 0x1498f8140/8148 (0x90 groups), returns the uint stored at +0x14 of the matching slot, else default. Same 0x1498f8xxx module as EC30/5EC5; outfit noun is a guess. Script returns it from a virtual Method_14(Method_4())."
}
```
