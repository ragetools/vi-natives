---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SCRIPT_VALUES_FOR_KEY

```c
// 0x5B18E7A46F12F62E
Any _GET_SCRIPT_VALUES_FOR_KEY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E87AB0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_SCRIPT_VALUES_FOR_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> script object: 142b19020 finds the hash in map 0x1498f80b8 (0x210-byte buckets), takes its list of dwords (+0xc count), creates a per-thread script object of type 0xFB9ED3D410EDB0D9 and appends each value (140e5eee0); callers iterate it (native.cs try-get wrapper); meaning of the map unknown"
}
```
