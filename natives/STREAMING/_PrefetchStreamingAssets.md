---
ns: STREAMING
aliases: ["PREFETCH_SRL"]
confidence: rage.tools estimate low
---
## _PREFETCH_STREAMING_ASSETS

```c
// 0xB2880CF59A968B44
void _PREFETCH_STREAMING_ASSETS(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04460BD0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_PREFETCH_STREAMING_ASSETS",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes a script array of 24-byte request entries and hands it to 142b3baa0 (streaming code shared with CLEAR_HD_AREA); one shared.cs call; noun guessed"
}
```
