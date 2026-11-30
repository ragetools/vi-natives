---
ns: MISC
aliases: ["_TRY_GET_GUID_RECORD_DATA"]
confidence: rage.tools estimate low
---
## _TRY_GET_STATE_FOR_GUID

```c
// 0x0D46664DF32F38CB
BOOL _TRY_GET_STATE_FOR_GUID(Entity p0, Any* p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A969C0",
 "calls": 16,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_STATE_FOR_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "144a99060 keys the guid into content map DAT_14a922c08/c10 and writes record int +100 and bytes +0x68/+0x69 (zeros if missing); story scripts compare the int with an id. Renamed to sort after _TRY_GET_SPAWN_POINT_FOR_GUID."
}
```
