---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_PERSCHAR_DEAD_STATE

```c
// 0xD3D194E53D8A2876
void _RESET_PERSCHAR_DEAD_STATE(Entity persChar);
```

## Parameters
* **persChar**:

## Research
```json
{
 "rva": "0x04BD5220",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(perschar handle) -> 144be4300: 140445600 resolves the perschar, instance +0x40: if state +0xC8 == 6 sets 0 and refreshes (1413b17e0); scripts pass _QUERY_PERSCHAR_INDEX_FROM_HASH(vicki/player_lucia) results; state meaning guessed | blind second reading: _RESET_PERSCHAR_ACTIVE_STATE"
}
```
