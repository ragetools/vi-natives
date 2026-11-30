---
ns: GRAPHICS
aliases: ["_RESTORE_SCRIPT_RENDER_DEFAULTS"]
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_SCRIPT_ENTITY_MASK_SETTINGS

```c
// 0x453A5B27FB788D81
void _RESET_SCRIPT_ENTITY_MASK_SETTINGS();
```

## Research
```json
{
 "rva": "0x03C12050",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "No args: zeroes DAT_147b9444c/50/54 and copies the defaults 147b94458/5c into 147b94444/48. Both calls come right after _REMOVE_ENTITY_FROM_ENTITY_MASK(player) in meditationminigame.cs; the values' meaning is unread. | blind second reading: _RESET_SCRIPT_ENTITY_MASK_SETTINGS"
}
```
