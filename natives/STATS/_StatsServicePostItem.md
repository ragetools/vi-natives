---
ns: STATS
confidence: rage.tools estimate low
---
## _STATS_SERVICE_POST_ITEM

```c
// 0x47BE20CE2B844077
void _STATS_SERVICE_POST_ITEM(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04464C70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STATS::_STATS_SERVICE_POST_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 143330360 -> 143330380: posts a message (vtable 0x1463ebde0, u32 payload) through 141158ad0 to service 0x14a922f98; scripts pass _GET_CURRENT_VEHICLE_ITEM(vehicle); placeholder word"
}
```
