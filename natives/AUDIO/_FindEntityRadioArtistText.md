---
ns: AUDIO
confidence: rage.tools exe-behaviour-medium
---
## _FIND_ENTITY_RADIO_ARTIST_TEXT

```c
// 0x4561E0BA4D1CE9CA
int _FIND_ENTITY_RADIO_ARTIST_TEXT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF39B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(entity) -> hash: entity radio emitter (FUN_14245d1b0) or vehicle audio +0x1C0 -> current station (FUN_145103000) -> current track index (FUN_142462c30: position into the station's track times) -> joaat(sprintf(\"%dA\", n)), the artist text label; twin 2698 uses \"%dS\"; only E..FR prefixes fit the bracket"
}
```
