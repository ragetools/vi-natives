---
ns: NETWORK
confidence: rage.tools exe-behaviour+list-signature-differs
---
## NETWORK_BAIL

```c
// 0x12B59CE98E74147F
void NETWORK_BAIL(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C14800",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "struct* (7 values) -> empty handler (lock only) in this build; its only caller fills the struct and calls it inside if (NETWORK_CAN_BAIL()); sorts between NETWORK_ARE_HANDLES_THE_SAME and NETWORK_CAN_BAIL, and before 0xF975; GTA V NETWORK_BAIL(int, int, int) is untaken"
}
```
