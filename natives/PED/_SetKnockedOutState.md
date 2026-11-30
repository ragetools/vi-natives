---
ns: PED
aliases: ["_SET_KNOCKOUT_INJURY_FLAG"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_KNOCKED_OUT_STATE

```c
// 0x01FA1D628C520E9D
void _SET_KNOCKED_OUT_STATE(Ped p0, BOOL knocked_out, BOOL immediate);
```

## Parameters
* **p0**:
* **knocked_out**:
* **immediate**:

## Research
```json
{
 "rva": "0x04BD73D0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Sets bit 28 at +0x14 of the ped's 0x15 component (created if missing), or queues an event when the BOOL is false. Single call precedes TASK_KNOCKED_OUT and SET_LOOTING_FLAG. | third blind reading agrees: _SET_KNOCKED_OUT_STATE_PERSISTENT"
}
```
