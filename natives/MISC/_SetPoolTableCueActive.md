---
ns: MISC
aliases: ["_SET_PROXY_ENABLED"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_POOL_TABLE_CUE_ACTIVE

```c
// 0x1447D878C2BBC92C
void _SET_POOL_TABLE_CUE_ACTIVE(int table, BOOL toggle);
```

## Parameters
* **table**:
* **toggle**:

## Research
```json
{
 "rva": "0x03E91230",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143e95a80 stores the bool at +0xbd0de of the pool table and pushes/pops mode 2 of a global state (1433778e0/143377970) on change; pool script sets 1 after _SET_POOL_CUE_ANGLE, 0 when leaving the shot | blind second reading: _SET_POOL_TABLE_CUE_ACTIVE"
}
```
