---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_IS_SIGNED_IN_FOR_ACCESS_AREA

```c
// 0xE3A87DD4FB9152ED
BOOL _NETWORK_IS_SIGNED_IN_FOR_ACCESS_AREA(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C15200",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "NETWORK::_NETWORK_IS_SIGNED_IN_FOR_ACCESS_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int area, int* code) -> 145ab6390 -> 141d26d80: local user index 145268610 (>=4 -> true, code 1), per-user sign-in state 1451180f0 (&~2==1 -> code 7), privilege vfunc +0x40(user, 0xd) -> code 0xb, area 6 extra checks; true with code 3 when fine; scripts call it before _NETWORK_CAN_ACCESS_AREA with the same area; IS_SIGNED_I sorts before the next named handler NETWORK_IS_SIGNED_ONL"
}
```
