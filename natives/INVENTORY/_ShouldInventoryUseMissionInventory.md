---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _SHOULD_INVENTORY_USE_MISSION_INVENTORY

```c
// 0xFCB571B66B36854D
BOOL _SHOULD_INVENTORY_USE_MISSION_INVENTORY();
```

## Return value

## Research
```json
{
 "rva": "0x03E92290",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "INVENTORY::_SHOULD_INVENTORY_USE_MISSION_INVENTORY",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns byte +0x77a3 of the manager 0x14a922bd8 under its reader lock (+0x77a8); shared returns early when it is set, right after 0xF67692D3(1). Subsystem guess from the manager.",
 "scripthook_vi_guess": "SHOULD_USE_METRIC_MEASUREMENTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
