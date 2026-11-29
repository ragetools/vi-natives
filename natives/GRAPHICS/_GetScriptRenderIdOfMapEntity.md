---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_RENDER_ID_OF_MAP_ENTITY

```c
// 0xA465BA109B2A16B7
int _GET_SCRIPT_RENDER_ID_OF_MAP_ENTITY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0C640",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(map entity id, render-target hash) -> int, -1 when the map entity does not resolve (143c21b20 then 1415b9640); the caller feeds it the hash from 0xC65C; the map-entity twin of 0x05DB53CE (entity) before SET_TEXT_RENDER_ID; sorts after GET_SCREEN_COORD_FROM_WORLD_COORD"
}
```
