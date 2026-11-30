---
ns: ENTITY
aliases: ["_SET_ENTITY_SHOWS_FOCUS_HIGHLIGHT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_TARGET_ASSIST_ENABLED

```c
// 0x3301ED661ADF9363
void _SET_ENTITY_TARGET_ASSIST_ENABLED(Entity p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C14DD0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Sets/clears bit 0 of the +0x14 flag word of the targetting component (SharedBy34_SetEntityTargettable) with create-on-demand; always paired with the +0x10 bit setter on cop peds. | third blind reading agrees: _SET_ENTITY_TARGET_ENABLED"
}
```
