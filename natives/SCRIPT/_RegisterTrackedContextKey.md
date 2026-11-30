---
ns: SCRIPT
aliases: ["PREVENT_PLAYER_ACTION"]
confidence: rage.tools estimate low
---
## _REGISTER_TRACKED_CONTEXT_KEY

```c
// 0xEE97F74570FB187B
void _REGISTER_TRACKED_CONTEXT_KEY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045052C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_REGISTER_TRACKED_CONTEXT_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_141731e30 hashes the tracker id into map 0x147bc4e40/48 (400-byte entries) and records the key; shared.cs calls it right after adding the key to its own map."
}
```
