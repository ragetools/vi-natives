---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _PICK_RANDOM_SCRIPT_AREA_ENTRY

```c
// 0x729BF23DF0F35D0D
int _PICK_RANDOM_SCRIPT_AREA_ENTRY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8E910",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(area id) -> a weighted random hash from the area's extension 0x6A list (weights +0xc, game RNG 0x146df5b88) (143e9a2a0); area from 0xD502D51366AA74F3(coords); PICK_ fits all three in order between _PAUSE_SCRIPT_TIMER and PIN_INTERIOR_IN_MEMORY"
}
```
