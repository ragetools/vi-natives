---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _UNREGISTER_SCRIPT_AREA_ENTITY_TRIGGERS

```c
// 0xC8A7A7186CBCDE09
void _UNREGISTER_SCRIPT_AREA_ENTITY_TRIGGERS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1A9D0",
 "calls": 51,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "143c1c2e0: key {0, area, 0} + current script -> 142b00f10(key, 1); the single remover 0x3354 (143c1c310) passes (area, index) with match flag 0; flag 1 skips the +0x18 compare, removing every entry of (area, script) from DAT_14ab6c798; plural of the 0x3354 name, sorts between it and 0x3CC4"
}
```
