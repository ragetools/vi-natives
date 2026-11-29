---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_ENABLED_LOCATION_GROUP

```c
// 0x43F6C662AC4B7271
void _CLEAR_ENABLED_LOCATION_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE170",
 "calls": 36,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_ENABLED_LOCATION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143cea8f0 -> 142f69b20(hash): group map DAT_149e250b0/b8 of the content-location manager (DAT_149e25070) -> list of location hashes; refreshes each location (140314900 on DAT_149e24fe0) then erases the group (142b157e0); 36 calls, all with 0xED9B520C; sorts after _CLEAR_DOOR_FLAGS_REQUEST and before 0x93AB; noun guessed"
}
```
