---
ns: LAW
aliases: ["_AMBIENT_FEATURE_SET_STATE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _APPLY_APPEARANCE_HEAT

```c
// 0xD317566F3DD50699
void _APPLY_APPEARANCE_HEAT(int value, int id, BOOL enabled);
```

## Parameters
* **value**:
* **id**:
* **enabled**:

## Research
```json
{
 "rva": "0x044BCBF0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Under lock finds/adds the 20-byte record for id, stores (value, bool) at +0xc/+0x10 and posts joaat 'appearance_heat' (0x12BAD7BD) on change; shared.cs sets/clears it with flag 1, whose removal also passes joaat 'appearance' (0xD96BFFE7). | adjudicated (new)"
}
```
