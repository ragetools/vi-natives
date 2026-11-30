---
ns: STATS
aliases: ["_STATS_SERVICE_POST_ITEM"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _STATS_UPDATE_RECORD_VEHICLE_ITEM

```c
// 0x47BE20CE2B844077
void _STATS_UPDATE_RECORD_VEHICLE_ITEM(int vehicle_item);
```

## Parameters
* **vehicle_item**:

## Research
```json
{
 "rva": "0x04464C70",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "One int; call site passes VEHICLE._GET_CURRENT_VEHICLE_ITEM(vehicle); shares callee with completion percentage. | third blind reading agrees: _STATS_UPDATE_VEHICLE_ITEM_USED"
}
```
