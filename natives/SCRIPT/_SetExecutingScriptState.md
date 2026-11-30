---
ns: SCRIPT
aliases: ["_SET_ACTIVE_SCRIPT_STATE"]
confidence: rage.tools estimate low
---
## _SET_EXECUTING_SCRIPT_STATE

```c
// 0x6DE2136BE44ECB8C
void _SET_EXECUTING_SCRIPT_STATE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8C1F0",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_EXECUTING_SCRIPT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes the current script thread (state !=7, +0x398==1), looks up its 16-byte id in map DAT_14a922d10 and writes record+0x44 = value; intro scripts set 3/0/7 around interaction and law events."
}
```
