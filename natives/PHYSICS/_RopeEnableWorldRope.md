---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_ENABLE_WORLD_ROPE

```c
// 0x1B6671E00CA94D27
void _ROPE_ENABLE_WORLD_ROPE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044616F0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PHYSICS::_ROPE_ENABLE_WORLD_ROPE",
 "estimate_confidence": "low",
 "estimate_evidence": "On the global rope manager *14ab6c900 calls 142e7c050(rope,1,toggle) for every rope of the hash group; compoundkoltstashhouse enables 0xF2FBC554/0x83F4BCD4 when its anim scene loads and 0x450A disables them"
}
```
