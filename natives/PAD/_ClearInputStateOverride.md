---
ns: PAD
confidence: rage.tools estimate low
---
## _CLEAR_INPUT_STATE_OVERRIDE

```c
// 0x3C57127C15FAD15A
void _CLEAR_INPUT_STATE_OVERRIDE(Hash p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7BD0",
 "calls": 110,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PAD::_CLEAR_INPUT_STATE_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash): looks the hash up in the input registry 14ab77b90 and, for an entry of kind +0x19 == 1, zeroes its active byte +0x18; 110 calls, often right after the control-request release 0xB02B"
}
```
