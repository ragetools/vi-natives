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
 "estimate_evidence": "0 args -> byte bitmask: bit1 from global 14abbe2e0, bits2+ from 14abbe2e1<<2, OR'd with a 54-user bool and 0x80 from 14a02d000 check; scriptbase tests (v & 3) and shared tests >0."
}
```
