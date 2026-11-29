---
ns: MAP
confidence: rage.tools estimate low
---
## _CLEAR_BLIPS_FOR_REGION

```c
// 0x5B5F6F49EEC1A08B
void _CLEAR_BLIPS_FOR_REGION(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BCFB0",
 "calls": 34,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_CLEAR_BLIPS_FOR_REGION",
 "estimate_confidence": "low",
 "estimate_evidence": "bracket,confidence:low,order: FUN_1444f7bb0(id) -> FUN_142a7f640(DAT_147bc7ea0, id): swiss-table lookup by int id in the region-blip manager (next to GPS DAT_147bc7e88); scripts pass the same ids (0x15F8F, 0x18BAE, 0x17834) that MAP_ENABLE_REGION_BLIP(id, 0x0490DEB3) enables, so it is its disable counterpart; true order of this run is CLEAR_BLIP < it < CLEAR_D.. (packet anchors SET_BLIP_SCALE/TASK"
}
```
