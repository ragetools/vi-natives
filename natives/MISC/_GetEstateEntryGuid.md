---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ESTATE_ENTRY_GUID

```c
// 0x38C1AF6813EE286F
Entity _GET_ESTATE_ENTRY_GUID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445DEA0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_ESTATE_ENTRY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> 2-cell Guid: finds the definition (1414d9d20) then the estate in table 147bd5a40 and returns +0x2c; scripts feed 7D0E's first hash and hand the Guid to 0xC6FD3C19"
}
```
