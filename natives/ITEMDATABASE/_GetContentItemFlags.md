---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_CONTENT_ITEM_FLAGS

```c
// 0xC2FB115B1654CE7E
unsigned int _GET_CONTENT_ITEM_FLAGS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82540",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_CONTENT_ITEM_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (guid) -> u32: 145258940 turns the guid into a 64-bit key, looked up in hash map DAT_14a922c08/c10, returns entry+0x24; scripts test bits 8, 0x8000, 0x10000 after the validity check 0x0FD8AD026B6D9320 and on 0xCF9E785D13044A44's guid; map shared with 0x4EF42D5028285F5F; bracket GET_CLOSEST_VEHICLE..GET_CONVERTIBLE_ROOF_STATE"
}
```
