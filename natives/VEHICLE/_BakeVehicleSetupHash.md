---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _BAKE_VEHICLE_SETUP_HASH

```c
// 0x07F708582FFBA237
unsigned int _BAKE_VEHICLE_SETUP_HASH(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A7F120",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_BAKE_VEHICLE_SETUP_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (itemHash, hash, array) -> u32: with arg2=0 looks the definition up by arg1 (list 14a4b9c2c/30) and hands its base hash and hash list to 1432e8450, else finds arg2 in table DAT_14a922f20 (same vehicle-item table as 0x3B68CCEB6494CEB8) and combines it with the script array; always called (item,0,0) on vehicle items, result passed to 0x6641A3E95C5A9BCF/0x0BD67FB8D7739376; bracket ATT"
}
```
