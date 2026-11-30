---
ns: NETWORK
confidence: rage.tools exe-ghidra-consensus-3
---
## _NETWORK_SET_REPLICATED_OBJECT_FLAGS

```c
// 0xB84489C0821288C7
void _NETWORK_SET_REPLICATED_OBJECT_FLAGS(Any p0, BOOL flag1, BOOL flag2);
```

## Parameters
* **p0**:
* **flag1**:
* **flag2**:

## Research
```json
{
 "rva": "0x04C15430",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Empty handler; its only callers pass a script object and bits 1 and 2 of its flags right after the stub 0x217B (_IS_REPLICATED_OBJECT_REGISTERED) returns true. | third blind reading agrees: _NETWORK_SET_REPLICATED_STATE_FLAGS"
}
```
