---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_ADD_POI

```c
// 0x3F78690E9BF05522
BOOL _TRY_ADD_POI(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E929C0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MAP::_TRY_ADD_POI",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&key struct, hash) -> bool: FUN_143e94cd0 -> FUN_142b13e50(&hash, key, key+0x10), then inserts (key, hash) into the map DAT_1498f8030 (0x90-byte blocks of 16); scripts pass hash 0xA581DCEC with GET_BLIP_COORDS nearby; POI is the model's word; manager shared with 0xB405, 0x05A3, 0x1911"
}
```
