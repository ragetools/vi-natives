---
ns: STREAMING
aliases: ["_0x82206BF62D26A401"]
confidence: rage.tools estimate low
---
## _START_UNLOADING_GUID_ASSET

```c
// 0x82206BF62D26A401
BOOL _START_UNLOADING_GUID_ASSET(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD91E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "STREAMING::_START_UNLOADING_GUID_ASSET",
 "estimate_confidence": "low",
 "estimate_evidence": "(Guid) -> bool: resolves the Guid to an id via map 0x147ed5820 (shared resolver); returns 1 for no id, else 0x14292eff0 on manager 0x1499aa6b8, the manager D439 adds requests to; one gamemodes loop call, result ignored."
}
```
