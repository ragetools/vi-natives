---
ns: AITRANSPORT
aliases: ["_REMOVE_VEHICLE_ACTIVE_EFFECT"]
confidence: rage.tools estimate low
---
## _REMOVE_TRANSPORT_EXTENSION

```c
// 0xF5297C699B69D355
void _REMOVE_TRANSPORT_EXTENSION(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D0B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AITRANSPORT::_REMOVE_TRANSPORT_EXTENSION",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle): if the vehicle has ECS slot 1, 1452477a0(id, 4, 0) finds its type-4 entry and removes it from the list at component 144db7a10 +0x3c0; one call right after SET_TRANSPORT_CONFIG_FLAG(veh, 51/50, 0)"
}
```
