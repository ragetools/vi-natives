---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _CAPTURE_PLAYER_POSITION

```c
// 0xD249F5808AAA44B2
void _CAPTURE_PLAYER_POSITION();
```

## Research
```json
{
 "rva": "0x03E82D60",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "(): 0x142940690 copies the local player position (0x14ab56e38 +0x70, converted by 0x144dc3790) to 0x147bb5270 and sets flag 0x147bdbfe8; scripts call it at the end of reset sequences; consumer not traced; sorts after _BLOCK_PED_CRIME_TYPE"
}
```
