---
ns: STREAMING
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_NAMED_PTFX_ASSET_ASYNC

```c
// 0x7C6958A17E7DE0FA
Any _REQUEST_NAMED_PTFX_ASSET_ASYNC(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044610B0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(asset hash, token, 0x8000002E) -> Task: hash looked up in streaming map 147bbaa18; literals scr_ie / scr_ie_haufw; scripts await the Task, then USE_PARTICLE_FX_ASSET; REQUEST_NAMED_PTFX_ASSET is taken elsewhere"
}
```
