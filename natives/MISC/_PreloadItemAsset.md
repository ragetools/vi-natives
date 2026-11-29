---
ns: MISC
confidence: rage.tools estimate low
---
## _PRELOAD_ITEM_ASSET

```c
// 0x813BB26FB97959B2
void _PRELOAD_ITEM_ASSET(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8C600",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_PRELOAD_ITEM_ASSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item key) -> 143811fd0: item in mod-item table DAT_14ab83eb8 (-> 143812160, map 0x148fe6888) else DAT_14a922f18; shared.cs calls it for each key of the new set that the old set lacks and then 0xC75A for each key of the old set: the request half of a load/unload pair; REQUEST_ cannot sort here (PLAY_VEHICLE_HORN_PATTERN..REFILL_)"
}
```
