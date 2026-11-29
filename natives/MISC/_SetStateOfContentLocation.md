---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_STATE_OF_CONTENT_LOCATION

```c
// 0xF7049FB4CE6EA969
void _SET_STATE_OF_CONTENT_LOCATION(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD8A00",
 "calls": 267,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_STATE_OF_CONTENT_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: switch on state (0 -> 4800 path, 2 -> 4B59, 3 -> 8741, 4/5 -> 0x142f69f50, other -> 0x14165ef50 generic state); bracket SET_PED_WALLA_DENSITY..SET_VEHICLE_POPULATION_BUDGET; placeholder noun"
}
```
