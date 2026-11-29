---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_CONTENT_LOCATION_ENABLED

```c
// 0xABB2FEE2751F2952
BOOL _IS_CONTENT_LOCATION_ENABLED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3F80",
 "calls": 104,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_CONTENT_LOCATION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: entry byte +0x28 of the 0x149e25070 table (flag 0); ids resolve to mtl_mud, ft_motel_shop, com_mech_intr, clb_party; bracket IS_CINEMATIC_CAM_SHAKING..IS_DOOR_CLOSED; engine word for the table not found (manager vtable 0x1463a1f60 has no RTTI)"
}
```
