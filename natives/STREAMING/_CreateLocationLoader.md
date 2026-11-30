---
ns: STREAMING
aliases: ["_CREATE_HASH_STATE_OBJECT"]
confidence: rage.tools estimate low
---
## _CREATE_LOCATION_LOADER

```c
// 0x30362AF8D0FB8956
Any _CREATE_LOCATION_LOADER();
```

## Return value

## Research
```json
{
 "rva": "0x032129E0",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "STREAMING::_CREATE_LOCATION_LOADER",
 "estimate_confidence": "low",
 "estimate_evidence": "Zero-arg factory: 143219f40 instantiates native script class 0x0D747A363EA73FDB (pool 0x148013080). Robbery/heist scripts store it and immediately call .LoadLocation(hash) on it; noun from that method."
}
```
