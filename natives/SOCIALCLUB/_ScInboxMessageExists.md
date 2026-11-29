---
ns: SOCIALCLUB
confidence: rage.tools estimate low
---
## _SC_INBOX_MESSAGE_EXISTS

```c
// 0x73F81ED2B2C0D074
BOOL _SC_INBOX_MESSAGE_EXISTS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C167D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SOCIALCLUB::_SC_INBOX_MESSAGE_EXISTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (message Guid) -> 143240140: find by Guid (14323eb60) and the availability test 143240180 used before every claim; one caller loops past Guids for which it is true"
}
```
