---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_POSSIBLE_PRESETS_FOR_VEHICLE_ITEM

```c
// 0x5E7295BC62A9C0D7
void _GET_POSSIBLE_PRESETS_FOR_VEHICLE_ITEM(int p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A855D0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_POSSIBLE_PRESETS_FOR_VEHICLE_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item hash, filter array or 0, &array) -> 144aae220: vehicle item table DAT_14a922f20 by key +0x20, enabled +0x19, copies the hashes (+0x20) of the item's linked list +0x2c/+0x30 (optional tag filter via 1401ec990) into a script array; same list C16C reads for a vehicle entity; \"PRESETS\" follows wave3's 0x6641 APPLY_VEHICLE_DATA_PRESET, the word is a guess; sorts after _GET_POSITIO"
}
```
