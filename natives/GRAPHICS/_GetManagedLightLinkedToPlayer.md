---
ns: GRAPHICS
aliases: ["_GET_MOVABLE_LIGHT_IS_ON"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_LINKED_TO_PLAYER

```c
// 0xC9FF06A12F33D1D1
BOOL _GET_MANAGED_LIGHT_LINKED_TO_PLAYER(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500200",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_LINKED_TO_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "light record byte +0x41; gamemodes combines it with +0x42 (0xA5D6) as a three-state editor option (neither / this / that); which anchor it names is a guess"
}
```
