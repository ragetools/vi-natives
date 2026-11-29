---
ns: NETWORK
confidence: rage.tools estimate low
---
## _GET_SUBSCRIPTION_STATUS

```c
// 0x895D8AE7D61C50ED
BOOL _GET_SUBSCRIPTION_STATUS();
```

## Return value

## Research
```json
{
 "rva": "0x04C13D20",
 "calls": 9,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "NETWORK::_GET_SUBSCRIPTION_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: no args -> 1, 2 or 3: 141a04b10(&DAT_14aad5e08) -> 1, else 1420aed50 -> 2, else 1440ec070 -> 3 (0 none); gamemodes polls it with 0x2721 (both != 1); between wave-3 0x4CE7 and GET_TIME_DIFFERENCE; noun a guess"
}
```
