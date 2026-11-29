---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _FORCE_MAP_STATE_CHANGES_THIS_FRAME

```c
// 0xB3F14DF572966FCA
void _FORCE_MAP_STATE_CHANGES_THIS_FRAME();
```

## Research
```json
{
 "rva": "0x03C190B0",
 "calls": 11,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "143c20600 sets byte DAT_14ab7ec18 = 1; 1406ecac0 walks the keyed map-state request list DAT_14ab7eb48 (current +0x130 / target +0x134, the _ADD_MAP_STATE_REQUEST / _HAS_MAP_STATE_PENDING_CHANGE records) and applies a pending change when that byte is set instead of waiting on 145385c20, then clears the byte every frame"
}
```
