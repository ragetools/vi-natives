---
ns: VOLUME
confidence: rage.tools estimate low
---
## _ADD_VEHICLE_DRIVING_SETTINGS_LINKED_VOLUMES

```c
// 0x655B8E304F96F85F
void _ADD_VEHICLE_DRIVING_SETTINGS_LINKED_VOLUMES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7E550",
 "calls": 40,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VOLUME::_ADD_VEHICLE_DRIVING_SETTINGS_LINKED_VOLUMES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (volume, int[] volumes) -> FUN_144abdd50: finds the area (FUN_144f1f810) and its type-0xC2 extension (FUN_144f93d60), then appends each valid area id of the array, deduplicated, to its list +0x40/+0x44/+0x48; always called right after _ADD_VEHICLE_DRIVING_SETTINGS_TO_VOLUME (0x4EFAAA8B, the next handler) on the same volume; sorts between ADD_BOUNDS_TO_AGGREGATE_VOLUME and it"
}
```
