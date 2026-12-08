---
ns: MAP
confidence: verified-medium
---
## GET_BLIP_COORDS

```c
// 0x684259FCDFE3CE68
Vector3 GET_BLIP_COORDS(Blip blip);
```

Returns the current world coordinates of the given blip, or `(0.0, 0.0, 0.0)` if `blip` is `0` or invalid.

Tested in the game on build 1.0.2.1 from a script fiber:
- `GET_BLIP_COORDS(0)` returned `(0.0, 0.0, 0.0)` without faulting.
- On a blip created with `BLIP_ADD_FOR_COORDS(0x63351D54, {-2304.606, -5472.638, 8.518})`, returned `(-2304.606, -5472.638, 8.518)`.
- After moving the same blip via `SET_BLIP_COORDS`, returned the updated coordinates `(-2234.606, -5562.638, 11.268)`.

## Parameters
* **blip**: Blip handle to query.

## Return value
World coordinates of the blip, or `(0.0, 0.0, 0.0)` when the handle is invalid.

## Examples
Read back a blip's coordinates

```cpp
if (MAP::DOES_BLIP_EXIST(blip)) {
    Vector3 pos = MAP::GET_BLIP_COORDS(blip);
}
```

## Research
```json
{
 "rva": "0x044BE560",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0x201C319797BDA603 (GET_BLIP_COORDS)"
}
```
