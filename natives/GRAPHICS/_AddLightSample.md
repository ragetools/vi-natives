---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _ADD_LIGHT_SAMPLE

```c
// 0x11368BCD95E31E73
Hash _ADD_LIGHT_SAMPLE();
```

## Return value

## Research
```json
{
 "rva": "0x044FBE80",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "GRAPHICS::_ADD_LIGHT_SAMPLE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14451cf70 reuses a free 0x90-byte slot or appends one to the list of object 0x14a02d000 (+0x24 count, +0x28 array) and returns its index; scripts pass the id to 0x0321DB0FF7E8A7FE and read a value back with 0xE8F471CC. Breaks soft order with neighbours."
}
```
