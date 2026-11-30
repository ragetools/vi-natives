---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_INTERACTION_INACTIVE

```c
// 0x3960C73EA0A64600
BOOL _IS_INTERACTION_INACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502F40",
 "calls": 30,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_INTERACTION_INACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "same interaction-handle resolver (class 0xD5CBB7E8), returns +0x80 != 1; scripts call 0x5CFF when it is false and 0xD54B when true, beside _IS_INTERACTION_DISABLED (+0x78); which state +0x80 is is guessed"
}
```
