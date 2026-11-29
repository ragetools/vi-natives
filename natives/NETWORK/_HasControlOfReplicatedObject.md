---
ns: NETWORK
confidence: rage.tools estimate low
---
## _HAS_CONTROL_OF_REPLICATED_OBJECT

```c
// 0x3B2296A3689A826F
int _HAS_CONTROL_OF_REPLICATED_OBJECT(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13E90",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "NETWORK::_HAS_CONTROL_OF_REPLICATED_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: stub: returns 1, argument (a script object, p0->f_8) unused; checked together with 0x92C3 and 0x217B before replicated fields are written after replication_barrier; between GET_TIME_DIFFERENCE and HAS_OBJECT_BEEN_BROKEN"
}
```
