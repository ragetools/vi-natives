---
ns: STREAMING
aliases: ["IS_ENTITY_IN_GAMEPLAY_CAM_VIEW"]
confidence: rage.tools estimate low
---
## _SUBMIT_GUID_REQUEST

```c
// 0xD439F72934628532
BOOL _SUBMIT_GUID_REQUEST(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD94E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "STREAMING::_SUBMIT_GUID_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(Guid) -> bool: resolves the Guid to an id, finds its 0x50-byte record in manager 0x1499aa6b8 table +0x228, checks its loaded state and appends it to the list at +0x20; returns 1 on success or when no id."
}
```
