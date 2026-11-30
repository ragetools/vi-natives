---
ns: PHYSICS
aliases: ["_ROPE_RELEASE_ALL_FLAGGED_ATTACHMENTS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _ROPE_RELEASE_ATTACHMENTS_WITH_FLAG

```c
// 0x32B070CDF4841B3F
void _ROPE_RELEASE_ATTACHMENTS_WITH_FLAG();
```

## Research
```json
{
 "rva": "0x04461A30",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "Walks every rope in list 149e44ec8 and releases each attachment whose byte +0xdd has bit 0x40 set, through _ROPE_RELEASE_FROM_END's routine; ecogroupfracking calls it during an anim scene phase. B's ALL_ sorts before 0xDC34. | adjudicated (new)"
}
```
