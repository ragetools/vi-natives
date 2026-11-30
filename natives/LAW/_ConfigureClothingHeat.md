---
ns: LAW
aliases: ["_CONFIGURE_FEATURE_STATE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _CONFIGURE_CLOTHING_HEAT

```c
// 0x08C4045CB9167622
void _CONFIGURE_CLOTHING_HEAT(int value, int id, BOOL enabled);
```

## Parameters
* **value**:
* **id**:
* **enabled**:

## Research
```json
{
 "rva": "0x044BD980",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Same per-id record table as D317; stores (value, bool) at +4/+8 and posts joaat 'clothing_heat' (0x51501CF7) on change; shared.cs sets/clears it with flag 8, whose removal also passes Hash('clothing'). | adjudicated (new)"
}
```
