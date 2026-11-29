---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_PAUSE_STATE_FLAGS

```c
// 0x720E1FEEB8C2F549
BOOL _GET_PAUSE_STATE_FLAGS();
```

## Return value

## Research
```json
{
 "rva": "0x03E86BE0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_PAUSE_STATE_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args -> byte bitmask built from 14523c910, 14523c900, 144f7b6a0 and 144eec1e0 (bits 1,2,4+,0x80); used by scriptbase near SET_SCRIPT_WITH_NAME_HASH_AS_NO_LONGER_NEEDED"
}
```
