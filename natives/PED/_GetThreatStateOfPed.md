---
ns: PED
confidence: rage.tools estimate low
---
## _GET_THREAT_STATE_OF_PED

```c
// 0xD12B57E626BBC4B2
int _GET_THREAT_STATE_OF_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87EA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_THREAT_STATE_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> int 0..3: 140baa060 reads ECS component 0x6 (144f68b80) +0xcc80; without it returns 3 when 1450a0e20(ped,0) holds, else 0; coastguardsnifferdog sets defensive-area volumes when the player's value is 1 or 2; what the state means is not shown"
}
```
