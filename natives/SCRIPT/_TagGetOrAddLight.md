---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_GET_OR_ADD_LIGHT

```c
// 0x00C44276B5567FED
BOOL _TAG_GET_OR_ADD_LIGHT(Hash tag, Hash scope);
```

## Parameters
* **tag**:
* **scope**:

## Return value

## Research
```json
{
 "rva": "0x04466DC0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tag,scope): 141eb4650 find-or-add on scope list +0x208/+0x210, state 2, like the other GET_OR_ADD workers; record type unidentified, noun only fits the sort window ITEM < x < LOCATION. | blind second reading: _TAG_GET_OR_ADD_EFFECT"
}
```
