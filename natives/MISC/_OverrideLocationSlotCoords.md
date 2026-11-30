---
ns: MISC
aliases: ["_OVERRIDE_CONTENT_LOCATION_SLOT_COORDS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _OVERRIDE_LOCATION_SLOT_COORDS

```c
// 0xD888AA4834E08439
void _OVERRIDE_LOCATION_SLOT_COORDS(Any locationSlot, Vector3 coords);
```

## Parameters
* **locationSlot**:
* **coords**:

## Research
```json
{
 "rva": "0x03CD4D20",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "141bf32b0: {location hash, slot} cell checked against the content-location record's slot count, then the Vector3 is stored per (location, slot) in 0x149e253b0 (0x20 entries); a zero vector removes it. Sites pass bone/offset positions. | adjudicated (A)"
}
```
