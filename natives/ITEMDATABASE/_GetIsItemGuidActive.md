---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_IS_ITEM_GUID_ACTIVE

```c
// 0x4EF42D5028285F5F
BOOL _GET_IS_ITEM_GUID_ACTIVE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83960",
 "calls": 75,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_IS_ITEM_GUID_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (guid) -> bool: same map as 0xC2FB115B1654CE7E (DAT_14a922c08), true when the entry exists with flag bit0 clear, else 1454bfc10(key); a script builds a constant guid and calls 0x7467DC6EF5A16C74(guid,1) when it is false; bracket GET_IS_BOAT_CAPSIZED..GET_IS_VEHICLE_ENGINE_RUNNING"
}
```
