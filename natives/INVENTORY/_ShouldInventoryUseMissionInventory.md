---
ns: INVENTORY
aliases: ["SHOULD_USE_METRIC_MEASUREMENTS"]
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
 "estimate_evidence": "confidence:low: () -> bool: reads byte +0x77a3 of the manager DAT_14a922bd8 under its lock (+0x77a8); 0xF67692D3 reads the same byte; shared returns early when it is set, just before _INVENTORY_USE_MISSION_INVENTORY(1, ...); bracket SETUP_SCRIPT_THREAD_TAG_SCOPE..SHOULD_USE_24_HOUR_CLOCK",
 "scripthook_vi_guess": "SHOULD_USE_METRIC_MEASUREMENTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
