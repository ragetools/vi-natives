---
ns: HUD
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_MISSION_HUD_SECTION_VISIBLE

```c
// 0x606094A750936A9A
BOOL _IS_MISSION_HUD_SECTION_VISIBLE();
```

## Return value

## Research
```json
{
 "rva": "0x044CC400",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: 1444d1650 reads mission HUD DAT_149e24de0 byte +0x192 under the same +0x1bc/+0x1b8 gate as 0x2500; scripts call 0x59C0(1)/0xFACD(1) when it is false. Field meaning guessed. | third blind reading agrees: _IS_MISSION_HUD_VISIBLE"
}
```
